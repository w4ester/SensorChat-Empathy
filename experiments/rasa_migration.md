# Rasa Migration Notes

May 21: Rasa released version 1.0.
Everything broke.

ModuleNotFoundError: No module named 'rasa_nlu'

The old separate packages (rasa-nlu, rasa-core) are now
merged into a single 'rasa' package. All imports changed.
