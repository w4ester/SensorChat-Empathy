#!/bin/bash
# SensorChat-Empathy - Raspberry Pi 4 Setup
#
# Tested on Raspberry Pi 4 (4GB) with Raspbian Buster.
# Takes about 20-30 minutes for full setup.
#
# IMPORTANT: DialoGPT will NOT run on the Pi.
# The Pi runs template mode only.
# For DialoGPT mode, use a laptop or server.

echo "==============================="
echo "  SensorChat-Empathy Pi Setup"
echo "==============================="
echo ""

# Update system
echo "Updating system packages..."
sudo apt-get update
sudo apt-get upgrade -y

# Install Python 3 and pip
echo "Installing Python 3..."
sudo apt-get install -y python3 python3-pip python3-venv

# Increase swap (Rasa needs more memory than Pi default)
echo "Increasing swap to 1GB..."
sudo dphys-swapfile swapoff
sudo sed -i 's/CONF_SWAPSIZE=100/CONF_SWAPSIZE=1024/' /etc/dphys-swapfile
sudo dphys-swapfile setup
sudo dphys-swapfile swapon

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv venv
source venv/bin/activate

# Install dependencies (no torch/transformers on Pi)
echo "Installing Python dependencies..."
pip install rasa==1.5.1
pip install rasa-sdk==1.5.2
pip install flask==1.1.1
pip install vaderSentiment==3.2.1
pip install pyttsx3==2.7

# Install spacy model
echo "Installing spacy language model..."
python -m spacy download en_core_web_sm

# Audio dependencies (for text-to-speech)
echo "Installing audio dependencies..."
sudo apt-get install -y espeak libespeak-dev

echo ""
echo "==============================="
echo "  Setup Complete"
echo "==============================="
echo ""
echo "  To run:"
echo "    source venv/bin/activate"
echo "    python pi/pi_main.py --interactive"
echo ""
echo "  To run web server:"
echo "    python web/app.py --port 5000"
echo ""
echo "  NOTE: DialoGPT is NOT available on Pi."
echo "  Template mode only. Use a laptop for"
echo "  DialoGPT experimental mode."
echo ""
echo "==============================="
