"""
DialoGPT Wrapper - First test with Microsoft's DialoGPT.
Trained on 147 million Reddit conversations.
"""

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

class DialoGPTWrapper:
    def __init__(self, model_name='microsoft/DialoGPT-medium'):
        print("Loading DialoGPT ({})...".format(model_name))
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForCausalLM.from_pretrained(model_name)
        self.temperature = 0.5
        print("DialoGPT loaded.")

    def generate(self, user_input, chat_history_ids=None):
        new_input_ids = self.tokenizer.encode(
            user_input + self.tokenizer.eos_token,
            return_tensors='pt'
        )
        if chat_history_ids is not None:
            bot_input_ids = torch.cat([chat_history_ids, new_input_ids], dim=-1)
        else:
            bot_input_ids = new_input_ids

        output_ids = self.model.generate(
            bot_input_ids,
            max_length=1000,
            pad_token_id=self.tokenizer.eos_token_id,
            no_repeat_ngram_size=3,
            temperature=self.temperature,
        )
        response = self.tokenizer.decode(
            output_ids[:, bot_input_ids.shape[-1]:][0],
            skip_special_tokens=True
        )
        return response, output_ids


    def generate_candidates(self, user_input, chat_history_ids=None, n=5):
        candidates = []
        for i in range(n):
            temp = self.temperature + (i * 0.05)
            original = self.temperature
            self.temperature = min(temp, 1.0)
            response, history = self.generate(user_input, chat_history_ids)
            candidates.append(response)
            self.temperature = original
        return candidates, history

    def reset_history(self):
        return None
