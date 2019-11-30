"""
DialoGPT Wrapper

Loads Microsoft's DialoGPT-medium and generates
conversational responses with context tracking.

DialoGPT was trained on 147 million Reddit conversations.
The upside: it generates remarkably human-sounding text.
The downside: it sometimes sounds like Reddit.

This wrapper handles:
  - Model loading (one-time, slow -- ~30 seconds)
  - Conversation history (appended for context)
  - Response generation with temperature control
  - Candidate generation (multiple responses for ranking)

IMPORTANT: This module requires a GPU or patience.
DialoGPT-medium is too large for a Raspberry Pi 4.
Pi deployments use template responses only.

Usage:
    wrapper = DialoGPTWrapper()
    response, history = wrapper.generate("The ramp is blocked again")
    response2, history = wrapper.generate("It makes me so angry", history)
"""

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer


class DialoGPTWrapper:
    """Wrapper around DialoGPT for empathetic conversation."""

    def __init__(self, model_name='microsoft/DialoGPT-medium', temperature=0.7):
        """Load model and tokenizer.

        This takes about 30 seconds on first run as it
        downloads the model weights (~1.5 GB).
        """
        print("Loading DialoGPT ({})...".format(model_name))
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForCausalLM.from_pretrained(model_name)
        self.temperature = temperature
        self.max_length = 1000
        print("DialoGPT loaded.")

    def generate(self, user_input, chat_history_ids=None):
        """Generate a single response.

        Returns (response_text, updated_history).
        Pass history back in on the next call to maintain
        conversation context.
        """
        # Encode user input with end-of-string token
        new_input_ids = self.tokenizer.encode(
            user_input + self.tokenizer.eos_token,
            return_tensors='pt'
        )

        # Append to conversation history
        if chat_history_ids is not None:
            bot_input_ids = torch.cat(
                [chat_history_ids, new_input_ids], dim=-1
            )
        else:
            bot_input_ids = new_input_ids

        # Generate response
        output_ids = self.model.generate(
            bot_input_ids,
            max_length=self.max_length,
            pad_token_id=self.tokenizer.eos_token_id,
            no_repeat_ngram_size=3,
            temperature=self.temperature,
        )

        # Decode only the new tokens
        response = self.tokenizer.decode(
            output_ids[:, bot_input_ids.shape[-1]:][0],
            skip_special_tokens=True
        )

        return response, output_ids

    def generate_candidates(self, user_input, chat_history_ids=None, n=5):
        """Generate multiple candidate responses for ranking.

        Used by the safety filter to pick the most empathetic
        response from several options. If all candidates fail
        the filter, the system falls back to template responses.
        """
        candidates = []
        for i in range(n):
            # Vary temperature slightly for diversity
            temp = self.temperature + (i * 0.05)
            original_temp = self.temperature
            self.temperature = min(temp, 1.0)

            response, history = self.generate(user_input, chat_history_ids)
            candidates.append(response)

            self.temperature = original_temp

        return candidates, history

    def reset_history(self):
        """Start a fresh conversation."""
        return None
