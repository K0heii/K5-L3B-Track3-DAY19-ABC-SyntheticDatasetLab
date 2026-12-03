"""Local sampling from a pinned Hugging Face causal language model."""

import os
from functools import lru_cache
from itertools import permutations

from src.pipeline_io import ROOT


def load_sampler(config):
    os.environ.setdefault("USE_TF", "0")
    os.environ.setdefault("USE_FLAX", "0")
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    checkpoint = config["model"]
    revision = config["model_revision"]
    options = {
        "revision": revision,
        "cache_dir": ROOT / ".cache" / "hf",
        "trust_remote_code": False,
    }
    tokenizer = AutoTokenizer.from_pretrained(checkpoint, **options)
    tokenizer.padding_side = "left"
    if tokenizer.pad_token_id is None:
        tokenizer.pad_token = tokenizer.eos_token
    model = AutoModelForCausalLM.from_pretrained(checkpoint, use_safetensors=True, **options)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model.to(device).eval()

    @lru_cache(maxsize=None)
    def answer_prefixes(people):
        prefixes = {}
        for order in permutations(people):
            answer = "Answer: " + ", ".join(order)
            tokens = tokenizer.encode(answer, add_special_tokens=False)
            tokens.append(tokenizer.eos_token_id)
            for index, token in enumerate(tokens):
                prefixes.setdefault(tuple(tokens[:index]), set()).add(token)
        return {prefix: sorted(tokens) for prefix, tokens in prefixes.items()}

    def sample(tasks, prompts, seed):
        torch.manual_seed(seed)
        # prefill: the reply starts with this text, the model writes the rest (names are not restricted)
        prefix = config.get("answer_prefix", "")
        texts = [
            tokenizer.apply_chat_template(
                [{"role": "user", "content": prompt}], tokenize=False, add_generation_prompt=True
            ) + prefix
            for prompt in prompts
        ]
        inputs = tokenizer(
            texts, padding=True, add_special_tokens=False, return_tensors="pt"
        ).to(device)
        prompt_width = inputs["input_ids"].shape[1]
        options = {}
        if config.get("constrain_answer_format", False):
            task_prefixes = [answer_prefixes(tuple(task["people"])) for task in tasks]

            def allowed_tokens(index, input_ids):
                prefix = tuple(input_ids[prompt_width:].tolist())
                return task_prefixes[index // config["k"]].get(prefix, [tokenizer.eos_token_id])

            options["prefix_allowed_tokens_fn"] = allowed_tokens
        with torch.inference_mode():
            output = model.generate(
                **inputs,
                max_new_tokens=config["max_tokens"],
                do_sample=True,
                temperature=config["temperature"],
                top_p=1.0,
                top_k=0,
                num_return_sequences=config["k"],
                pad_token_id=tokenizer.pad_token_id,
                **options,
            )
        texts = tokenizer.batch_decode(
            output[:, prompt_width:], skip_special_tokens=True
        )
        # after a prefilled "Answer:" later lines are run-on text; free reasoning is kept whole
        return [(prefix + (text.split("\n")[0] if prefix else text), checkpoint) for text in texts]

    return sample
