#!/bin/bash

GITHUB_USER="mihirkothari"
REPO_NAME="tfsa-ai-predictor"

mkdir $REPO_NAME
cd $REPO_NAME
git init

cp -r ../data ./data
cp -r ../scripts ./scripts
cp -r ../app ./app
cp requirements.txt .
cp -r ../.github ./.github

git add .
git commit -m "Initial commit - TFSA AI Predictor"

# Push using GH CLI
gh repo create $GITHUB_USER/$REPO_NAME --public --source=. --remote=origin --push
