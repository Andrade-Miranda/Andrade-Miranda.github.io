---
permalink: /
title: "About me"
author_profile: true
redirect_from: 
  - /about/
  - /about.html
---

<div style="text-align: justify;">
  <p>I am an Associate Professor (Maître de Conférences) at IMT Mines Alès, where I am a member of the SyCoIA (Complex Systems and Artificial Intelligence) research unit and the CORTEX (COntext-aware, RobusT and EXplainable AI) research theme. My research focuses on trustworthy and multimodal artificial intelligence, with particular interest in medical imaging and biomedical applications. I develop and evaluate AI methods that are robust, explainable, uncertainty-aware, and capable of operating reliably in complex and changing environments, with a strong emphasis on their translation to real-world applications.</p>

  <p>Previously, I was a researcher at <a href="https://nouveau.univ-brest.fr/latim/fr">LaTIM</a> (UMR 1101 INSERM, Brest, France), where I worked on artificial intelligence for medical image analysis and computational modeling. I hold a Ph.D. in Biomedical Engineering from Universidad Politécnica de Madrid, an M.Sc. in Systems and Services Engineering for the Information Society from the same institution, and a Bachelor's degree from Escuela Superior Politécnica del Litoral (ESPOL), Guayaquil, Ecuador.</p>

  <p>My research interests span deep learning, computer vision, multimodal learning, foundation models, and trustworthy AI. A central part of my work investigates the reliability and generalizability of AI systems, including uncertainty estimation, robustness to domain shifts, explainability, model auditing, and quality assessment. I am particularly interested in understanding when and why AI models fail, how these failures can be detected and mitigated, and how human knowledge and interaction can be incorporated into AI systems to support more reliable decision-making. These methodological questions are explored primarily in medical imaging and oncology, including multimodal imaging, segmentation, quantitative biomarker extraction, and clinical decision support, while increasingly extending to other complex application domains.</p>

  <p>More broadly, my research aims to contribute to robust, explainable, adaptive, and human-centered AI systems, bridging methodological advances in artificial intelligence with their validation and deployment in real-world environments.</p>
</div>

{% include recent-publications.html %}
{% if recent_papers.size > 0 %}
<section aria-labelledby="recent-publications">
  <h2 id="recent-publications">Recent Publications</h2>
  <ul>
    {% for paper in recent_papers limit:3 %}
      {% include publication-entry.html paper=paper %}
    {% endfor %}
  </ul>
  <p><a href="{{ '/publications/' | relative_url }}#publications">View all publications</a> · <a href="{{ site.author.googlescholar | escape }}">Google Scholar</a></p>
</section>
{% endif %}

<div style="text-align: justify;"> 
  <h2>📰 News!</h2>

  <p><strong>🏆 New Project: TWIN-OPHTHALMO</strong></p>
  <p><strong style="color: #52adc8;">2027:</strong> TWIN-OPHTHALMO, a Horizon Europe Twinning project, will strengthen research excellence and innovation capacity in artificial intelligence for ophthalmology through collaboration between the Slovak University of Technology in Bratislava (STU), Lappeenranta-Lahti University of Technology (LUT), and Institut Mines-Télécom (IMT).</p>
  <p>🔗 <strong>Project summary:</strong> <a href="/publications/#twin-ophthalmo">Read about TWIN-OPHTHALMO</a></p>

  <hr style="margin: 24px 0;">

  <p><strong>📄 Paper Alert</strong></p>

<p><strong style="color: #52adc8;">April 2026:</strong> Our article <em>Temporally Consistent and Controllable Video Generation of 2D Cine CMR via Latent Space Motion Modeling</em> has been accepted to <strong> ISBI 2026</strong> 🎉</p> 
<p>🔗 <strong>Conference Paper:</strong> <a href="https://hal.science/hal-05558722/" target="_blank">Read on HAL</a></p> 

<hr style="margin: 24px 0;">

<p><strong>🎤 Interview Highlight</strong></p>

<p><strong style="color: #52adc8;">May 2026:</strong> You can find my interview for the <strong>PINKCC Challenge</strong> at the link below, where I discuss our approach and contributions.</p> 
<p>🔗 <strong>Interview:</strong> <a href="https://imtech.imt.fr/2026/02/17/imagerie-medicale-des-algorithmes-pour-mieux-diagnostiquer-le-cancer-de-lovaire/" target="_blank">Read the interview</a></p>

<hr style="margin: 24px 0;">

  <p><strong>📄 Paper Alert</strong></p>

<p><strong style="color: #52adc8;">November 2025:</strong> Our article <em>Exploring learning transferability in deep segmentation of colorectal cancer liver metastases</em> has now been published in <strong>Computers in Biology and Medicine</strong> 🎉</p> 
<p>🔗 <strong>Journal Paper:</strong> <a href="https://www.sciencedirect.com/science/article/pii/S0010482525014283" target="_blank">Read on ScienceDirect</a></p> 

<hr style="margin: 24px 0;">
  
<p><strong style="color: #52adc8;">June 2025:</strong> <p><strong>🏆 3rd Prize Winner in the PINKCC Challenge</strong></p>
<p>
  🔗 <a href="https://www.imt-mines-ales.fr/actualites/team-imt-mines-ales-wins-3rd-prize-pinkcc-challenge" target="_blank">
    IMT Mines Alès News
  </a> &nbsp;|&nbsp;
  💼 <a href="https://www.linkedin.com/posts/mines-ales_une-%C3%A9quipe-dimt-mines-al%C3%A8s-remporte-le-3e-activity-7341482175868895233-p199?utm_source=share&utm_medium=member_desktop&rcm=ACoAAAQwi9cBP2twcKxocchX9eBCFZ5t__2019c" target="_blank">
    LinkedIn Post
  </a>
</p>

<hr style="margin: 24px 0;">

  <p><strong>📄 Paper Alert</strong></p>

<p><strong style="color: #52adc8;">June 2025:</strong> Our article <em>Towards More Reliable Prostate Cancer Detection: Incorporating Clinical Data and Uncertainty in MRI Deep Learning</em> has now been published in <strong>Computers in Biology and Medicine</strong> 🎉</p> <p>Congrats to <strong>Kamilia</strong> for this great work!!!</p>
<p>🔗 <strong>Journal Paper:</strong> <a href="https://www.sciencedirect.com/science/article/pii/S0010482525007917" target="_blank">Read on ScienceDirect</a></p>

  <p><strong style="color: #52adc8;">January 2025:</strong> Three papers have been accepted to <strong>ISBI 2025</strong> 🎉</p>
  <ul>
    <li><em>Advancing treatment response assessment of hepatic metastases using AI-driven volumetric analysis</em></li>
    <li><em>Instance-aware deep learning for liver metastasis segmentation</em></li>
    <li><em>PI-RADS inspired architecture: A new deep learning approach to detect clinically significant prostate cancer on MRI</em></li>
  </ul>
  <p>Congrats to <strong>Marwan</strong> and <strong>Kamilia</strong>!!! </p>

  <p><strong style="color: #52adc8;">January 2025:</strong> Our dataset paper <em>"GIRAFE: Glottal Imaging Dataset for Advanced Segmentation, Analysis, and Facilitative Playbacks Evaluation"</em> has been accepted in <strong>Data in Brief</strong></p>
  <p>🔗 <strong>GitHub Repository:</strong> <a href="https://github.com/Andrade-Miranda/GIRAFE" target="_blank">GIRAFE</a></p>
  <p>🔗 <strong>Journal Paper:</strong> <a href="https://www.sciencedirect.com/science/article/pii/S2352340925001088" target="_blank">Read on ScienceDirect</a></p>
</div>
