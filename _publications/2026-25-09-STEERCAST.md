---
title: 'SteerCast: Retrieval-Based Latent Steering for Decoder-Only Time Series Forecasting'
collection: publications
permalink: /publications/2026-25-09-STEERCAST
excerpt: 'Authors: Van Dai Do, Huu Hiep Nguyen, Minh Hoang Nguyen, **Hung Le** <br><a href="https://openreview.net/forum?id=DRNgEw9MBD">Link</a>'
date: 2026-09-25
venue: '<span style="color:blue">NeurIPS</span>'
---
Time series forecasting aims to predict future values from historical observations and auxiliary features. We propose \textbf{SteerCast}, a retrieval-based latent steering method that improves decoder-only forecaster at inference time, without updating its parameters. SteerCast constructs a database from the training set by storing a representation of each history window together with a \emph{steering vector} computed in the forecaster's latent space, defined as the difference between representations induced by the ground-truth continuation and by the model's own prediction. At test time, SteerCast retrieves nearest neighbors for a query history, aggregates their steering vectors, and injects the resulting signal into the forecaster's hidden states at every step of autoregressive generation, guiding predictions toward trajectories consistent with similar training cases. Experiments across diverse multivariate benchmarks and multiple horizons show that SteerCast consistently improves forecasting accuracy over the fine-tuned backbone and retrieval-based baselines, while requiring no additional training beyond the original fine-tuning and using only the training set as a retrieval corpus.<br/>
<br/>
<a href="https://openreview.net/forum?id=DRNgEw9MBD">Link</a>
 
