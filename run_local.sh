#!/bin/bash
# train model and run backend (without docker)
python3 backend/train_and_create_model.py
python3 backend/app.py
