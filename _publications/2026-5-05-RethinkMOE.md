---
title: 'Rethinking Sparse Mixture of Experts from a Unified Perspective'
collection: publications
permalink: /publications/2026-5-05-RethinkMOE
excerpt: 'Authors: Giang Do, **Hung Le**, Truyen Tran<br> <a href="https://openreview.net/forum?id=PMYAEsMEm5">Link</a>'
date: 2026-5-05
venue:  <span style="color:blue">ICML</span>
---
Sparse Mixture of Experts (SMoE) models scale the capacity of models while maintaining constant computational overhead. SMoE methods fall into two categories: Token Choice, which routes each token to a fixed number of experts, and Expert Choice, which assigns a fixed number of tokens to each expert. However, the use of fixed budgets for tokens or experts causes both approaches to select irrelevant token–expert pairs or overlook critical assignments, which degrades overall performance. To fill that gap, we rethink SMoE from a unified perspective through the lens of linear programming, which provides a general formulation for SMoE models. Furthermore, we introduce Unified Sparse Mixture of Experts (USMoE), a novel framework comprising a unified mechanism and a unified score to overcome these limitations. We provide both theoretical justification and empirical evidence demonstrating USMoE's effectiveness. Extensive evaluations across diverse data settings (clean and corrupted), multiple domains (including texts and vision tasks), and different learning approaches (training-free and training-based) show that USMoE not only delivers significant performance improvements over existing SMoE methods, but also enables more flexible expert selection budgets, reducing inference costs without compromising model performance.
<br/>
<a href="https://openreview.net/forum?id=PMYAEsMEm5">Link</a>
 
