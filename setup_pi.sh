#!/bin/bash
# SensorChat-Empathy - Raspberry Pi 4 Setup
echo "==============================="
echo "  SensorChat-Empathy Pi Setup"
echo "==============================="
sudo apt-get update
sudo apt-get install -y python3 python3-pip python3-venv
# Increase swap for Rasa
sudo dphys-swapfile swapoff
sudo sed -i 's/CONF_SWAPSIZE=100/CONF_SWAPSIZE=1024/' /etc/dphys-swapfile
sudo dphys-swapfile setup
sudo dphys-swapfile swapon
python3 -m venv venv
source venv/bin/activate
pip install rasa==1.0.2 flask==1.0.2 vaderSentiment==3.2.1
echo "Setup complete!"
echo "NOTE: Rasa training needs the swap increase."
echo "Run: rasa train in rasa_bot/ directory"
