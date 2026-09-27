---
title: 'CausalPlan: Empowering Efficient LLM Multi-Agent Coordination Through Causality-Driven Planning'
collection: publications
permalink: /publications/2026-24-09-CAUSALPLAN
excerpt: 'Authors: Minh Hoang Nguyen, Van Dai Do, Dung Nguyen, Thin Nguyen, **Hung Le** <br><a href="https://openreview.net/forum?id=Zk87VXBW8A">Link</a>'
date: 2026-09-24
venue: '<span style="color:blue">TMLR</span>'
---
Large language model (LLM) agents often generate causally invalid plans in multi-agent coordination tasks due to reliance on spurious statistical correlations rather than grounded causal reasoning, leading to poor task performance. We propose CausalPlan, a framework that enforces causal consistency in LLM planning by embedding learned structural knowledge directly into the decoding process. CausalPlan first extracts a Structural Causal Action (SCA) model, which learns a policy-level causal graph from agent trajectories to capture how prior actions and current environment states influence future decisions. The learned SCA guides planning by reweighting candidate action tokens during generation and providing grounded alternatives when causal violations are detected. By embedding causal knowledge, CausalPlan constrains planning to causal-consistent behaviors under the learned causal model without requiring fine-tuning. We evaluated CausalPlan on the Overcooked-AI benchmark across five multi-agent tasks and four LLMs: Gemma-7B, Llama-8B, Qwen-14B and Llama-70B. Experimental results show that CausalPlan consistently reduces causally invalid actions and improves task completion in both AI-AI and human-AI collaboration settings, outperforming strong LLMs and reinforcement learning baselines. Our findings demonstrate that causality-driven planning is essential for deploying efficient, interpretable, and robust multi-agent systems.
<br/>
<a href="https://openreview.net/forum?id=Zk87VXBW8A">Link</a>
 
