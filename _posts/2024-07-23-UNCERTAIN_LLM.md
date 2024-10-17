---
title: 'Uncertainty, Confidence, and Hallucination in Large Language Models'
date: 2024-07-23
permalink: /posts/2024-07-23-UNCERTAIN_LLM
tags:

- LLM
- Uncertainty
- Conformal Prediction
- Hallucination

---
How to Spot When Your Large Language Model is Misleading You

### Table of Content

- LLM Is Just Making Stuff Up

- Detecting Deception: Tools and Methods for Identifying LLM Falsehoods

- Score-based Approaches for Uncertainty Estimation in LLMs

   + Heuristic Uncertainty as a Clue

   + Quantifying Uncertainty with Information Theory

- Model-based Hallucination Detection

   + LLM as Evaluators

   + Simple Conformal Predictors

- Final Thoughts: The Future of LLM Hallucination Detection

![Spotting Hallucination](https://substackcdn.com/image/fetch/f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F3ed9ddb8-5e33-4383-970e-87f9d27d8daf_1024x1024.jpeg)

## LLM Is Just Making Stuff Up
Ever have a conversation with a large language model that sounds super confident, spitting out facts that seem...well, a little fishy? 🐟 You're not alone. One of the biggest challenges in working with Large Language Models (LLMs) is verifying the correctness of their output. Despite their advanced capabilities, LLMs can sometimes generate information that appears accurate but is fabricated. This phenomenon, known as 👉 hallucination, can lead to misinformation and erode trust in AI systems.
Hallucination in AI is not a new phenomenon. Deep learning models, in general, are notorious for their over-confidence in predictions. For instance, in classification tasks, these models can assign a very high probability to a label prediction, even when the prediction is incorrect [1]. Deep learning models can be misleading in how powerful they truly are.

<a href="https://hungleai.substack.com/p/uncertainty-confidence-and-hallucination">Read the full article</a>
