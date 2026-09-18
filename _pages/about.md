---
permalink: /
title: "Homepage of Dr. Hung Le"
excerpt: "About me"
author_profile: true
redirect_from: 

- /about/
- /about.html

---

## About

I am Hưng, a senior lecturer and <a href="https://www.arc.gov.au/funding-research/funding-schemes/discovery-program/discovery-early-career-researcher-award-decra" target="_blank">Australian Research Council DECRA Fellow </a> at <a href="http://a2i2.deakin.edu.au" target="_blank">Applied Artificial Intelligence Initiative (A2I2)</a>, 
<a href="https://www.deakin.edu.au" target="_blank">Deakin University</a>. I lead Small Learning Model Group to build capable AI with small compute.

## News

{%- capture rawContent -%}
  {%- include_relative news.md -%}
{%- endcapture -%}
<br>
{{rawContent}}

## Research Focus

<div style="background-color:LightPink">
Inspired by biological systems and traditional computer architectures, I am deeply passionate about advancing the capacity of neural networks for representational (the what) and functional (the how) learning in computer science. 
My current research focuses on pioneering advancements in deep learning, reinforcement learning, and artificial memory to develop <i>robust, generalizable and human-like AI solutions</i> for long-term sequence modeling and decision-making. These technologies support diverse applications.
My students and I have made significant contributions in the following areas:
</div>
<br>
**1. Robust Neural Networks with Artificial Neural Memory:**   
- Created novel [architectures that incorporate artificial neural memory](/posts/2021-11-10-Arch){:target="_blank"}, leading to breakthroughs in multi-modal and generative AI. ✏️ [KDD18](https://dl.acm.org/doi/10.1145/3219819.3219981){:target="_blank"}, [NeurIPS18](https://dl.acm.org/doi/10.5555/3326943.3327082){:target="_blank"}, [ICLR22](https://openreview.net/forum?id=Harn4_EZBw){:target="_blank"}
- Developed foundational theories for memory mechanisms and emerging capabilities in deep models, enabling more effective learning and reasoning in neural networks. ✏️ [ICLR19](https://openreview.net/forum?id=r1xlvi0qYm){:target="_blank"}, [ICML20](https://dl.acm.org/doi/abs/10.5555/3524938.3525465){:target="_blank"}, [ICLR23†](https://openreview.net/forum?id=0f-0I6RFAch){:target="_blank"}, [ICLR25†](https://openreview.net/forum?id=1Iu2Yte5N6){:target="_blank"}
- Investigated the design and implementation of [neural computers](/posts/2021-11-13-PM){:target="_blank"} akin to Universal Turing Machines, capable of handling diverse tasks such as continual learning, machine reasoning and reinforcement learning. ✏️ [ICLR20](https://openreview.net/forum?id=rkxxA24FDr){:target="_blank"}, [ICML22](https://proceedings.mlr.press/v162/le22b.html){:target="_blank"}
- Devised a general memory module that enhances the generalization and reasoning capabilities of various deep learning models from small RNNs to giant LLMs. ✏️ [TMLR24](https://openreview.net/forum?id=dyQ9vFbF6D){:target="_blank"}, [TMLR25](https://openreview.net/forum?id=tmdwuU2uKs){:target="_blank"}, [EMNLP2026](https://openreview.net/forum?id=2Sf5ne83Su){:target="_blank"}

**2. Human-Aligned Artificial Intelligence:**    

- Developed alignment strategies for LLMs, leveraging collective models or external memories to enhance model generalization and safety. ✏️ [AAAI25](files/mrpo.pdf){:target="_blank"}, [ACL25†](https://openreview.net/forum?id=XJIYS7s6Il){:target="_blank"}, [EMNLP25†](https://openreview.net/forum?id=VpRQTsfcdG){:target="_blank"}
- Causality-aware models for interpretable decision-making and integrating structural reasoning into deep models. ✏️ [IJCAI25†](https://openreview.net/forum?id=emns7tgDOq){:target="_blank"}, [TMLR25†](https://openreview.net/forum?id=sNzBi8rZTy){:target="_blank"}
- [Hallucination and uncertainty estimation](/posts/2024-07-23-UNCERTAIN_LLM){:target="_blank"} for modern AI models such as LLMs. ✏️ [AAAI26†](https://openreview.net/forum?id=7inKMt7s2X){:target="_blank"}

**3. Sustainable Autonomous Agents:**   

- Designed [agents that leverage memory](/posts/2021-11-10-MemRL){:target="_blank"} to improve decision-making while using less computation. ✏️ [NeurIPS21](https://dl.acm.org/doi/10.5555/3540261.3542580){:target="_blank"}, [AAMAS24](https://dl.acm.org/doi/10.5555/3635637.3662964){:target="_blank"}, [ICLR2025](https://openreview.net/forum?id=We5z3UEnUY){:target="_blank"}
- Developed memory-based optimization approaches to improve sample-efficiency in reinforcement learning. ✏️ [NeurIPS22](https://dl.acm.org/doi/abs/10.5555/3600270.3601198){:target="_blank"}, [AAAI22](https://ojs.aaai.org/index.php/AAAI/article/view/20694/){:target="_blank"}

**4. Specialized Data Modeling for Science and Industry**
- Pioneered advanced time-series forecasting techniques that support a broad range of scientific and engineering applications. ✏️ [ICDM26†](https://arxiv.org/abs/2606.18986){:target="_blank"}, [ICML26†](https://arxiv.org/abs/2605.21088){:target="_blank"}, [ICDM25](https://arxiv.org/abs/2510.01206){:target="_blank"}
- Advanced OCR and document intelligence using machine learning techniques for robust text extraction, layout understanding, and automated information processing. ✏️ [TMLR23†](https://openreview.net/forum?id=wzRE5kTnl3){:target="_blank"}

Note: † means student works.

## Applications

<div style="background-color:Azure">
I have applied these techniques to time-series, dialogue systems, healthcare, human-ai symbiosis, material science, robotics and gaming applications, demonstrating a commitment to advancing AI capabilities across various domains through innovative research and practical applications. The following are some key ongoing projects:
</div>
<br>
**1. Complex Time-series System Forecasting Reinforced by Expert Knowledge**

This project leverages LLMs and memory techniques with reinforcement learning to integrate expert knowledge for [time-series forecasting](/posts/2023-09-11-CFK){:target="_blank"}. It aims to enhance predictive accuracy in critical areas like healthcare and material science, driving informed decision-making and fostering advancements in forecasting models. This project has been awarded a [DECRA25 grant](/grants/2024-08-25-DECRA){:target="_blank"} of $428,331 AUD.

**2. Obedient Large Language Models (LLMs)**

As LLMs rapidly advance, the need for obedient LLMs is urgent—without it, these models can generate outputs that ignore user needs, values, or ethics. LLMs must be designed to listen and follow orders precisely. By incorporating techniques like [uncertainty estimation](/posts/2024-07-23-UNCERTAIN_LLM){:target="_blank"} and [alignment strategies](/posts/2024-02-19-HALLM){:target="_blank"}, LLMs can be trained to reliably follow human instructions, ensuring their outputs align with societal expectations and ethical standards, while reducing risks and ensuring more controlled, effective [human-ai symbiosis](/posts/2021-11-10-HAI){:target="_blank"}.
This project has secured a valuable seed investment of $10,000 USD through [Cohere For AI Research Grant](/grants/2024-12-21-COHERE_API){:target="_blank"}.

<!---
## Current Projects
- <a href="/posts/2021-11-10-Arch">**Neural Memory Architecture**</a> <br>
*Construct cognitive architectures using deep neural networks* 
- <a href="/posts/2021-11-10-MemRL">**Lean Reinforcement Learning**</a> <br>
*Endow RL agents with memory to achieve sample-efficiency* 
- <a href="/posts/2021-11-10-HAI">**Human-AI Symbiosis**</a> <br>
*Build trustworthy AI agents that are aware of human's needs* 
- <a href="/posts/2023-09-11-CFK">**Complex System Forecasting with Domain Knowledge**</a> <br>
*Advanced time-series prediction with expert knowledge* 
-->

## Past Research Projects
- **Elucidating Human Brain Connectivity Through Deep Learning and Network Analysis** (my collobrative project with Deakin's School of IT, 2021-2023)
<a href="https://thaihungle.github.io/grants/2021-01-08-MAAP" target="_blank">Project Details</a>
- **Memory and Attention in Deep Learning** (my PhD at Deakin University, 2017-2020)
  <a href="files/thesis_main.pdf" target="_blank">**PhD. Thesis**</a>. My great supervisors: <a href="https://truyentran.github.io" target="_blank">A/Prof.  Truyen Tran</a> and <a href="https://svethav.github.io" target="_blank">Prof.  Svetha Venkatesh</a>
- **Graphical & Topic Model** (when I did Master at HUST with A/Prof. Khoat Than, 2016-2017 dropout)
- **Kalman Filter & Optimal Control** (when I worked at Viettel R&D, 2015-2017)
- **Fuzzy Logics** (when I did Bachelor Honours at HUST with A/Prof. Khang Tran, 2015)
