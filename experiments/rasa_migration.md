# Rasa Migration Notes

May 21: Rasa released version 1.0.
Everything broke.

ModuleNotFoundError: No module named 'rasa_nlu'

The old separate packages (rasa-nlu, rasa-core) are now
merged into a single 'rasa' package. All imports changed.


## Import Changes
Old: from rasa_nlu.training_data import load_data
New: from rasa.nlu.training_data import load_data

## Training Changes
Old: python -m rasa_nlu.train --config nlu_config.yml
New: rasa train

Total time lost: about 3 days
