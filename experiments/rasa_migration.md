# Rasa Migration Notes

From rasa-nlu + rasa-core (separate packages)
to rasa 1.0 (unified package)

## What Happened

Started the project May 5 using tutorials that referenced
the old separate packages:
  pip install rasa-nlu
  pip install rasa-core

On May 21, Rasa released version 1.0 which merged both
packages into a single `rasa` package. All the import
paths changed.

## Import Changes

Old:
  from rasa_nlu.training_data import load_data
  from rasa_nlu.model import Trainer
  from rasa_core.agent import Agent

New:
  from rasa.nlu.training_data import load_data
  from rasa.nlu.model import Trainer
  from rasa.core.agent import Agent

## Config Changes

Old: Separate nlu_config.yml and core_config.yml
New: Single config.yml with pipeline and policies sections

## Training Changes

Old:
  python -m rasa_nlu.train --config nlu_config.yml --data data/nlu.md
  python -m rasa_core.train --config core_config.yml --stories data/stories.md

New:
  rasa train

## The Errors

ModuleNotFoundError: No module named 'rasa_nlu'
  - This is the one that told me 1.0 had dropped

ImportError: cannot import name 'FallbackPolicy' from 'rasa.core.policies'
  - FallbackPolicy moved to a different location

TypeError: __init__() got an unexpected keyword argument 'nlu_threshold'
  - FallbackPolicy API changed in 1.0

## Timeline

May 5-18: Built with old packages
May 21: Rasa 1.0 released
May 22: Everything broke
May 23-25: Migrated to new unified package
May 25: Everything working again

Total time lost: about 3 days
Total value gained: cleaner architecture

## Lesson

Starting a project right when a framework does a major
version bump is bad timing. But at least I only had
2 weeks of code to migrate, not 2 years.
