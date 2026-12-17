---
permalink: /
title: "Zhedong Zheng (郑哲东)"
seo_title: "Zhedong Zheng | Computer Vision, University of Macau"
excerpt: "Assistant Professor at the Faculty of Information Science and Computing (FIC), University of Macau; PI of the AIGC-DL Lab. Creator of University-1652. 80+ papers, H-index 43. Recruiting PhD & postdocs."
author_profile: true
classes: wide
redirect_from: 
  - /about/
---


<head> 
	<style>
		.paper-card {
		  background-color: var(--ct-card-bg); /* 淡灰色背景 */
		  padding: 16px;
		  border-radius: 12px;
		  box-shadow: 0 2px 5px var(--ct-card-shadow); /* 初始轻微阴影 */
		  margin-bottom: 16px;
		  transition: all 0.25s ease-in-out;
		}
		
		.author {
			text-decoration: none !important;
			color: var(--ct-heading);
		}
	    a.code-link {
	      color: var(--ct-heading) !important;
	    }

	    a.zhihu-link {
	      color: var(--ct-zhihu) !important;
	    }

	    a.video-link {
	      color: var(--ct-link-pdf) !important;
	    }

	    a.pdf-link {
	      color: var(--ct-link-pdf) !important;
	    }
		.oral-tag {
		  color: var(--ct-accent);
		}

	    /* 可选 hover 效果 */
	    a.code-link:hover {
	      color: var(--ct-heading) !important;
	    }

	    a.zhihu-link:hover  {
	      color: var(--ct-zhihu-hover) !important;
	    }

	    a.video-link:hover {
	      color: var(--ct-link-pdf) !important;
	    }

	    a.pdf-link:hover{
	      color: var(--ct-link-pdf-hover) !important;
	    }
		.author:hover {
			text-decoration: underline;
			color: var(--ct-author-hover);
		}
		/* 悬停时的弹起效果 */
		.paper-card:hover {
		  transform: translateY(-4px); /* 微微上移 */
		  box-shadow: 0 8px 16px var(--ct-card-shadow-h); /* 增强阴影 */
		}

		/* ===== 杂志感（新增区块样式） ===== */
		/* The slogan is a subtitle, not a second headline: keep it below the
		   page title in size and weight, and let it breathe on one line. */
		.hero-slogan {
		  font-family: Georgia, "Times New Roman", serif;
		  font-size: 26px; font-weight: 600; line-height: 1.3;
		  letter-spacing: -0.01em; margin: 8px 0 4px 0; color: var(--ct-heading);
		  text-wrap: balance;
		}
		.hero-slogan .accent { color: var(--ct-accent); }
		.hero-cn {
		  font-family: Georgia, "Times New Roman", serif;
		  font-size: 15px; color: var(--ct-text-2); margin-bottom: 10px;
		}
		@media screen and (max-width: 768px) {
		  .hero-slogan { font-size: 20px; }
		  .hero-cn { font-size: 13px; }
		}
		.pillars { display: flex; gap: 10px; flex-wrap: wrap; margin: 12px 0 6px 0; }
		.pillar {
		  border: 1px solid var(--ct-card-border); background: var(--ct-surface); border-radius: 999px;
		  padding: 7px 15px; font-size: 14px; color: var(--ct-heading);
		}
		.pillar b { color: var(--ct-accent); font-weight: 600; }
		.talks-row { display: flex; gap: 18px; flex-wrap: wrap; margin-bottom: 8px; }
		.talk-card {
		  flex: 1; min-width: 220px; background: var(--ct-surface); border: 1px solid var(--ct-card-border);
		  border-radius: 14px; overflow: hidden; transition: all 0.25s ease-in-out;
		  display: block; text-decoration: none !important; color: var(--ct-heading);
		}
		.talk-card:hover { transform: translateY(-4px); box-shadow: 0 8px 16px var(--ct-card-shadow-h); }  
			.talk-card .thumb { position: relative; }  
			.talk-card .thumb img { width: 100%; display: block; aspect-ratio: 16/9; object-fit: cover; }  
			.talk-card .dur {  
			  position: absolute; right: 10px; bottom: 10px; background: rgba(20,17,14,0.82);  
			  color: #fff; font-size: 12px; padding: 2px 8px; border-radius: 5px;  
			}  
			.talk-card .lang {  
			  position: absolute; left: 10px; top: 10px; background: rgba(20,17,14,0.82);  
			  color: #fff; font-size: 11px; letter-spacing: 0.06em; padding: 3px 9px; border-radius: 999px;  
			}  
			.talk-card .start {  
			  position: absolute; left: 10px; bottom: 10px; background: rgba(20,17,14,0.82);  
			  color: #fff; font-size: 12px; padding: 2px 8px; border-radius: 5px;  
			}
		.talk-body { padding: 14px 16px 16px; }
		.talk-body h3 {
		  font-family: Georgia, "Times New Roman", serif; font-size: 17px;
		  line-height: 1.35; margin: 0 0 4px 0; color: var(--ct-heading);
		}
		.talk-cn { font-size: 13px; color: var(--ct-text-2); margin-bottom: 10px; }
		.talk-meta { font-size: 12px; color: var(--ct-text-3); }
		.talk-watch { display: inline-block; font-size: 13.5px; font-weight: 600; color: var(--ct-accent); margin-top: 8px; }
		.quote-block {
		  border-left: 3px solid var(--ct-accent); padding: 6px 0 6px 20px; margin: 22px 0;
		}
		.quote-block p {
		  font-family: Georgia, "Times New Roman", serif; font-size: 18px;
		  line-height: 1.55; color: var(--ct-heading); margin: 0;
		}
		.quote-block cite {
		  font-style: normal; font-size: 12.5px; color: var(--ct-text-3); letter-spacing: 0.04em;
		  margin-top: 8px; display: block; text-transform: uppercase;
		}
		.quote-label { font-size: 12px; color: var(--ct-accent); letter-spacing: 0.12em; text-transform: uppercase; font-weight: 600; }
		h2.mag { font-family: Georgia, "Times New Roman", serif; }
		/* 「Google Scholar Search Ranking」卡片里的三行关键词：整行可点，但静止时
		   与加链接前完全一致（继承卡片字体与颜色、无下划线），只在 hover 给下划线
		   作为可点的提示。同卡片里 Person_reID_baseline_pytorch 那条也是无下划线，
		   保持一致。
		   必须带 .page__content 前缀：主题有 `.page__content a{text-decoration:underline}`
		   （0,1,1），单写 .rank-link（0,1,0）会被它压掉，静止状态就带下划线了。 */
		.page__content a.rank-link { color: inherit; text-decoration: none; }
		.page__content a.rank-link:hover,
		.page__content a.rank-link:focus-visible { text-decoration: underline; }

	</style>
</head>
 
<meta name="keywords" content="Zhedong Zheng, 郑哲东, University of Macau, AIGC, Spatial Intelligence, Data-Centric AI, Object Re-identification, Person Re-ID, Vehicle Re-ID, Geo-localization, Domain Adaptation, Computer Vision, Deep Learning, Generative AI, 3D Vision, PhD positions Macau, Postdoc positions, Computer Vision Professor">
		   
<p class="hero-role">Assistant Professor · University of Macau · AIGC-DL Lab</p>  
<p class="hero-slogan">Better data, reliable AI. 更好的数据，更可靠的 AI</p>

Hi! I am a tenure-track **Assistant Professor** at the [Faculty of Information Science and Computing, University of Macau](https://www.fic.um.edu.mo/people/zhedongzheng/), hosting the [AIGC-DL Lab](https://www.fic.um.edu.mo/research/laboratories/ai-generated-content-aigc-and-data-centric-learning-laboratory/). Previously a postdoctoral research fellow at [NUS](https://www.comp.nus.edu.sg/) with [Prof. Tat-Seng Chua](https://www.chuatatseng.com) and [Prof. Angela Yao](https://www.comp.nus.edu.sg/~ayao/). I received my Ph.D. from the [ReLER Lab](https://reler.net/), [University of Technology Sydney](https://www.uts.edu.au/) (supervised by [Prof. Yi Yang](https://scholar.google.com/citations?user=RMSuNFwAAAAJ) and [Dr. Liang Zheng](https://zheng-lab.cecs.anu.edu.au/)), and my Bachelor’s degree from [Fudan University](https://www.fudan.edu.cn) (2016). I have published **80+ papers** at top-tier venues <a href='https://scholar.google.com/citations?user=XT17oUEAAAAJ'><img src="https://img.shields.io/endpoint?logo=Google%20Scholar&url=https%3A%2F%2Fcdn.jsdelivr.net%2Fgh%2Flayumi%2Flayumi.github.io@google-scholar-stats%2Fgs_data_shieldsio.json&labelColor=f6f6f6&color=9cf&style=flat&label=citations" alt="googlescholar"></a>.

<div style="display:flex; gap:20px; flex-wrap:wrap; margin: 24px 0 28px 0;">

  <div style="flex:1; min-width:200px; background:var(--ct-card-bg); border-radius:12px; padding:18px 20px; text-align:center; box-shadow:0 2px 6px var(--ct-card-shadow);">
    <div style="font-size:13px; color:var(--ct-text-2); margin-bottom:6px;">Google Scholar Search Ranking</div>
    <div style="font-size:21px; font-weight:700; line-height:1.35;">
      <a class="rank-link" href="https://scholar.google.com/citations?view_op=search_authors&mauthors=label:object_re_identification" title="Search authors labelled “Object Re-identification” on Google Scholar"><span style="color:var(--ct-rank-1);">#2</span> Object Re-ID</a><br>
      <a class="rank-link" href="https://scholar.google.com/citations?view_op=search_authors&mauthors=label:uncertainty_estimation" title="Search authors labelled “Uncertainty Estimation” on Google Scholar"><span style="color:var(--ct-rank-2);">#3</span> Uncertainty Estimation</a><br>
      <a class="rank-link" href="https://scholar.google.com/citations?view_op=search_authors&mauthors=label:data_centric_ai" title="Search authors labelled “Data-centric AI” on Google Scholar"><span style="color:var(--ct-rank-3);">#6</span> Data-Centric AI</a>
    </div>
  </div>

  <div style="flex:1; min-width:200px; background:var(--ct-card-bg); border-radius:12px; padding:18px 20px; text-align:center; box-shadow:0 2px 6px var(--ct-card-shadow);">
    <div style="font-size:13px; color:var(--ct-text-2); margin-bottom:6px;">Open Source Impact</div>
    <div style="font-size:28px; font-weight:700; color:var(--ct-heading);">
      > 9.2k
    </div>
    <div style="font-size:14px; color:var(--ct-text-2); margin-top:4px;">GitHub Stars</div>
	<div style="font-size:12px; color:var(--ct-text-3); margin-top:6px;">incl. <a href="https://github.com/layumi/Person_reID_baseline_pytorch" style="color:var(--ct-text-2); text-decoration:none;">Person_reID_baseline_pytorch</a> · 4.4k \&#9733;</div>
  </div>

  <div style="flex:1; min-width:200px; background:var(--ct-card-bg); border-radius:12px; padding:18px 20px; text-align:center; box-shadow:0 2px 6px var(--ct-card-shadow);">
    <div style="font-size:13px; color:var(--ct-text-2); margin-bottom:6px;">Academic Output</div>
    <div style="font-size:22px; font-weight:700; line-height:1.35;">
      <span style="color:var(--ct-success);">80+</span> papers<br>
      H-index <span style="color:var(--ct-success);">43</span><br>
      <span style="color:var(--ct-success);">15k+</span> citations
    </div>
  </div>

</div>

Code ➞ [GitHub](https://github.com/layumi) &nbsp;·&nbsp; Publication ➞ [SCI](https://www.webofscience.com/wos/author/record/434956) &nbsp;·&nbsp; [SCOPUS](https://www.scopus.com/authid/detail.uri?authorId=57200174037) &nbsp;·&nbsp; [Google Scholar](https://scholar.google.com/citations?hl=en&user=XT17oUEAAAAJ) &nbsp;·&nbsp; [CV]({{ site.url }}{{ site.baseurl }}/files/zhedong-resume.pdf)



<div style="display:flex; gap:30px; flex-wrap:wrap; margin-bottom:20px;">

<div style="flex:1; min-width:240px;">

<h2 class="mag"><i class="fa-solid fa-bullhorn fa-beat"></i> Open Positions</h2>
<p style="color:var(--ct-accent-2);">
<ul>
  <li>🎓 <strong>Ph.D. Students</strong> (Aug. 2027 intake, fully funded)</li>
  <li>🔬 <strong>Postdocs</strong> (multiple funding lines, rolling basis / start anytime)</li>
  <li>📚 <strong>Master Students</strong> (incoming Aug. 2027 intake; contact me early for full two-year research training)</li>
</ul>
<a href="https://zdzheng.xyz/recruitment/" style="color:var(--ct-accent-2);">
→ Join Us
</a>
</p>

</div>

<div style="flex:2; min-width:240px;">

<h2 class="mag"><i class="fa-regular fa-compass fa-shake"></i> Research Interests</h2>

{% include pyramid.html %}

</div>

</div>


<h2 class="mag"><i class="fa-solid fa-microphone-lines"></i> Selected Talks</h2>
<p style="color:var(--ct-text-2); font-size:14px;">One invited talk in English, two public talks in Chinese — from person re-identification, to drone-view spatial intelligence, to multimedia UAVs for the low-altitude economy.</p>

<div class="talks-row">

  <a class="talk-card" href="https://www.bilibili.com/video/BV1yjysB9EZ5/?t=3031">
    <div class="thumb">
      <img src="https://zdzheng.xyz/images/asi.webp" alt="Aerial Spatial Intelligence invited talk thumbnail" loading="lazy">
      <span class="lang">EN · INVITED TALK</span>
      <span class="start">Talk at 50:31</span>
      <span class="dur">141 min</span>
    </div>
    <div class="talk-body">
      <h3>Aerial Spatial Intelligence: Perception, Understanding and Decision Making</h3>
      <div class="talk-cn">航空空间智能：感知、理解与决策 · Invited Talk @ UAVM Workshop, ACM MM 2025</div>
      <div class="talk-meta">2025 · 194 views · full workshop recording</div>
      <span class="talk-watch">Watch →</span>
    </div>
  </a>

  <a class="talk-card" href="https://www.bilibili.com/video/BV138TszsEW9/">
    <div class="thumb">
      <img src="https://zdzheng.xyz/images/uav.webp" alt="Multimedia UAVs talk thumbnail" loading="lazy">
	  <span class="lang">ZH · INVITED TALK</span>
      <span class="dur">31 min</span>
    </div>
    <div class="talk-body">
      <h3>Multimedia UAVs: Capturing the World from a New Perspective</h3>
      <div class="talk-cn">赋能低空经济：无人机从感知到决策</div>
      <div class="talk-meta">2025 · 2.1k views · Bilibili</div>
      <span class="talk-watch">Watch →</span>
    </div>
  </a>

  <a class="talk-card" href="https://www.bilibili.com/video/BV11K4y1f7eQ/">
    <div class="thumb">
      <img src="https://zdzheng.xyz/images/retid.webp" alt="Person Re-ID to Drone Localization talk thumbnail" loading="lazy">
	  <span class="lang">ZH · INVITED TALK</span>
      <span class="dur">58 min</span>
    </div>
    <div class="talk-body">
      <h3>From Person Re-Identification to Drone Localization</h3>
      <div class="talk-cn">从行人重识别到无人机定位</div>
      <div class="talk-meta">2020 · 12.7k views · Bilibili</div>
      <span class="talk-watch">Watch →</span>
    </div>
  </a>

</div>


<h2 class="mag"><i class="fa-regular fa-lightbulb"></i> Research Philosophy</h2>

<div class="quote-label">Spatial Intelligence</div>
<div class="quote-block">
  <p>"Drones could serve as the third platform to deal with the geo-localization problem."</p>
  <cite>University-1652: A Multi-view Multi-source Benchmark for Drone-based Geo-localization · ACM MM 2020</cite>
</div>

<div class="quote-label">Uncertainty Estimation</div>
<div class="quote-block">
  <p>"We explicitly estimate the prediction uncertainty during training to rectify the pseudo label learning."</p>
  <cite>Rectifying Pseudo Label Learning via Uncertainty Estimation · IJCV 2021</cite>
</div>

<div class="quote-label">Data-centric AIGC</div>
<div class="quote-block">
  <p>"Given the inherent cognitive uncertainty within reward models, we explicitly leverage the prediction variance as an uncertainty indicator."</p>
  <cite>Ctrl-U: Robust Conditional Image Generation via Uncertainty-aware Reward Modeling · ICLR 2025</cite>
</div>


<h2 class="mag"><i class="fa-solid fa-mug-hot fa-bounce"></i> News</h2>
<ul>
	<li> <strong>ICLR 2027:</strong> 3 papers - 
	<a href="https://zdzheng.xyz/publication/Can-Visi2027">Think from the Sky</a>, 
	<a href="https://zdzheng.xyz/publication/WideUAV-2027">WideUAV</a>, 
	<a href="https://zdzheng.xyz/publication/Uncertai2027">Few-Step Video Generation</a>
	</li>
	<li><strong>PI</strong>, FDCT/0209/2025/AMJ, 2026–2029, MOP 1.66M</li>
	<li> <strong>NeurIPS 2026:</strong> <a href="https://zdzheng.xyz/publication/VSearche2026">Multimodal Search Agent</a></li>
	<li> <strong>ACM MM 2026:</strong> 2 papers - 
	<a href="https://zdzheng.xyz/publication/Scale-ad2026">Dynamic Aerial Matching</a>, 
	<a href="https://zdzheng.xyz/publication/Acoustic2026">Audio-Visual Seg.</a>
	</li>
	<li> <strong>ECCV 2026 Workshop:</strong> <a href="https://www.aicitychallenge.org/">AI City Challenge Track4</a></li>
	<li> <strong>ACL 2026:</strong> 2 papers - 
		<a href="https://zdzheng.xyz/publication/Cultivat2026">Multimodal Forgery Reasoning</a>, 
		<a href="https://zdzheng.xyz/publication/Generati2026">Facial  Forgery Report</a>
	</li>
	<li> <strong>SIGIR 2026:</strong> <a href="https://zdzheng.xyz/publication/Pretrain2026">Pretrain then Adapt</a></li>
    <li><strong>ACM MM 2026 Workshop:</strong> Aerial-view Imaging 
      <a href="https://zdzheng.xyz/ACMMM2026Workshop-UAV/">[Call for Papers]</a>
    </li>
	<li> <strong>TVCG 2026:</strong> <a href="https://zdzheng.xyz/publication/Look-Com2026">🎨 Look, Compare and Draw </a></li>
	<li> <strong>CVPR 2026:</strong> <a href="https://zdzheng.xyz/publication/The-Cohe2026">Manipulation Detection</a></li>
	<li> <strong>ICLR 2026:</strong> <a href="https://zdzheng.xyz/publication/SketchTh2026">Efficient LLM</a></li>
	<li>Our work on multimedia aerial vision was <strong>showcased</strong> at the <a href="https://youtu.be/XYFWzEeey6g?si=dRHTX2V0kaZ_oIHY&t=10">UM 45th Anniversary Open Day</a></li>
</ul>

<details>
  <summary>Past News (2025-2020)</summary>
  <ul> 
      <li><strong>NeurIPS 2025:</strong> 2 papers — 
         <a href="https://zdzheng.xyz/publication/WeatherP2025"> WeatherPrompt</a>, 
         <a href="https://zdzheng.xyz/publication/VimoRAG-2025"> Motion Generation</a>
       </li>
     <li><strong>PI</strong>, FDCT/0043/2025/RIA1, 2025–2028, MOP 2.13M</li>
     <li><strong>ACM MM 2025:</strong> 2 papers — 
       <a href="https://zdzheng.xyz/publication/UniAD-In2025"> Anomaly Detection</a>, 
       <a href="https://zdzheng.xyz/publication/Domain-A2025"> Neural Painting - BNI Track <span class="oral-tag">(<i class="fas fa-star"></i>Oral)</span></a>
     </li>
     <li><strong>ICCV 2025:</strong> 3 papers — 
       <a href="https://zdzheng.xyz/publication/Video2BE2025">Video2BEV</a>, 
       <a href="https://zdzheng.xyz/publication/Beyond-W2025">Anomaly Retrieval <span class="oral-tag">(<i class="fas fa-star"></i>Highlight)</span></a>, 
       <a href="https://zdzheng.xyz/publication/Harnessi2025">3D Detection</a>
     </li>
     <li><strong>ICLR 2025:</strong> <a href="https://zdzheng.xyz/publication/Ctrl-u-R2025">Conditional Generation</a></li>
     <li><strong>ACM WWW 2025:</strong> <a href="https://zdzheng.xyz/publication/From-Dat2025">Text-based Person Search</a></li>
	 <li><strong>ACM MM 2024:</strong> <a href="https://zdzheng.xyz/publication/Transfer2024">Domain Adaptation <span class="oral-tag">(<i class="fas fa-star"></i>Oral)</span></a></li>
     <li><strong>ECCV 2024:</strong> 3 papers — 
        <a href="https://zdzheng.xyz/publication/Towards-2024">Text-guided Geolocalization</a>, 
        <a href="https://zdzheng.xyz/publication/Depth-aw2024">Blind Image Decomposition</a>, 
        <a href="https://zdzheng.xyz/publication/Approach2024">Unsupervised 3D Object Detection</a>
     </li>
	 <li><strong>ACM MM 2025 Workshop:</strong> Aerial-view Imaging 
	    <a href="https://zdzheng.xyz/ACMMM2025Workshop-UAV/">[Call for Papers]</a>
	 </li>
	 <li><strong>ACM MM Asia 2025 Brave New Idea Track:</strong> 
	    <a href="https://mmasia2025.org/brave_new_ideas" style="color: var(--ct-link-pdf); font-weight: bold;">Call for Papers</a> 
	    <span style="background: var(--ct-tag-bg); padding: 2px 6px; border-radius: 3px; margin-left: 5px;">New</span>
	 </li>
    <li><strong>ACM MM 2024 Workshops:</strong> 
      <a href="https://zdzheng.xyz/ACMMM2024Workshop-UAV/">Aerial-view Imaging</a>, 
      <a href="https://videorelation.nextcenter.org/MMGR24/">Multimodal Learning</a>
    </li>
    <li><strong>ICLR 2024:</strong> 
      <a href="https://zdzheng.xyz/publication/Composed2024">Compositional Retrieval</a> 
      <a href="https://github.com/Monoxide-Chen/uncertainty_retrieval">[code]</a>
    </li>
    <li><strong>ACM ICMR 2024 Workshop:</strong> Multimedia Object Re-ID 
      <a href="https://zdzheng.xyz/MORE2024/">[Call for Papers]</a>
    </li>
    <li><strong>ACM MM 2023:</strong> 2 papers — 
      <a href="https://zdzheng.xyz/publication/Towards-2023">Text-image Re-ID</a>, 
      <a href="https://zdzheng.xyz/publication/PiPa-Pix2023">Domain Adaptation</a>
    </li>
    <li><strong>CVPR 2023:</strong> 2 papers — 
      <a href="https://zdzheng.xyz/publication/Context-2023">Weather Removal</a>, 
	  <a href="https://zdzheng.xyz/publication/Are-Bina2023">Video Moment Retrieval</a>
	</li>  
    <li><strong>IJCV 2022:</strong> <a href="https://zdzheng.xyz/publication/U-turn-C2022">Adversarial Retrieval</a></li>
    <li><strong>TNNLS 2022:</strong> <a href="https://zdzheng.xyz/publication/Paramete2022">3D Human Re-ID</a></li>
    <li><strong>TIP 2022:</strong> 2 papers — 
      <a href="https://zdzheng.xyz/publication/Adaptive2022">AdaBoost Adaptation</a>, 
      <a href="https://zdzheng.xyz/publication/Joint-Re2022">Drone Geolocalization</a>
    </li>
    <li><strong>CVPR 2022:</strong> <a href="https://zdzheng.xyz/publication/Multi-Vi2022">NeRF</a></li>
    <li><strong>ICME 2022:</strong> Special Session on Responsible Retrieval 
      <a href="https://zdzheng.xyz/ICME2022SS/">[Call for Papers]</a>
    </li>
    <li><strong>Ph.D. Thesis:</strong> Chancellor’s List</li>
    <li><strong>Award:</strong> 2021 IEEE CAS Outstanding Young Author Award 
      <a href="https://ieee-cas.org/award/outstanding-paper-awards/outstanding-young-author-award#recipients">[link]</a>
    </li>
    <li><strong>IJCV 2021:</strong> 
      <a href="https://zdzheng.xyz/publication/Rectifyi2021">Uncertainty</a> 
      <a href="https://github.com/layumi/Seg_Uncertainty">[code]</a>
    </li>
    <li><strong>ACM MM 2020:</strong> Drone-view Dataset 
      <a href="https://zdzheng.xyz/publication/Universi2020">[PDF]</a> 
      <a href="https://github.com/layumi/University1652-Baseline">[Dataset]</a> 
      <a href="https://www.youtube.com/embed/dzxXPp8tVn4?vq=hd1080">[Video]</a> 
      <a href="https://zdzheng.xyz/files/ACM-MM-Talk.pdf">[Slide]</a>
    </li>
  </ul>
</details>


<!---	
<li> People live in a 3D world. Why not conduct representation learning in the 3D space? <a href="https://arxiv.org/abs/2006.04569">[arXiv]</a> <a href="https://github.com/layumi/person-reid-3d">[code]</a></li>
<li> We have achieved the <strong>1st</strong> place in AICity Challenge Vehicle Re-id Track, CVPR 2020. <a href="https://github.com/layumi/AICIty-reID-2020">[code] </a></li>
<li> Two papers to appear at IJCAI 2020. <a href="https://zdzheng.xyz/publication/Unsuperv2020">[PDF1]</a><a href="https://github.com/layumi/Seg_Uncertainty">[code1]</a><a href="https://zdzheng.xyz/publication/Real-Wor2020">[PDF2]</a>
	<a href="https://github.com/huangzhikun1995/IPM-Net">[code2]</a></li>
<li> One paper to appear at CVPR 2019 as oral presentation. <a href="https://zdzheng.xyz/publication/Joint-di2019">[PDF]</a><a href="https://www.youtube.com/watch?v=ubCrEAIpQs4">[3-min video]</a> <a href="https://github.com/NVlabs/DG-Net">[code]</a></li>
<li> One paper to appear at ECCV 2018. <a href="https://arxiv.org/abd/1807.08260">[arXiv]</a> <a href="https://github.com/RoyalVane/MMAN">[code]</a> </li>
<li> One paper to appear at CVPR 2018. <a href="https://arxiv.org/abs/1711.10295">[arXiv]</a> <a href="https://github.com/zhunzhong07/CamStyle">[code]</a> </li>
<li> One paper to appear at ICCV 2017 as spotlight presentation. <a href="https://arxiv.org/abs/1701.07717">[arXiv]</a> <a href="https://github.com/layumi/Person-reID_GAN"> [code]</a> </li>
-->


<h2 class="mag"><i class="fa-solid fa-palette fa-beat"></i> Others</h2>
<ul>
<li>  <a href="https://www.youtube.com/watch?v=kI3Oc-sxSoA">Shanghai</a> is my hometown, and it is a lovely place to have a sightseeing tour. </li>
<li>  I was a poster maker when I studied at Fudan University. You may check out <a href="https://zdzheng.xyz/poster_page">my posters</a>.</li>
<li>  I sometimes write Chinese blogs and share insights at <a href="https://www.zhihu.com/people/zhengzhedong">Zhihu</a>.</li>
</ul>
Do not press the red button!

<a href="https://zdzheng.xyz/redbutton.html"> <img src="https://zdzheng.xyz/images/red.webp" alt="red" width="50" height="50"></a>
<a href="https://zdzheng.xyz/greenbutton.html"> <img src="https://zdzheng.xyz/images/green.webp" alt="green" width="50" height="50"> </a>

<!-- Lab mascot animation (walking logo) removed 2026-09-28:
     it was flagged by Lighthouse as the mobile LCP element (absolute + JS-positioned + loading=lazy)
     and caused ~57ms forced reflow. Also saved 54.9KB of image transfer.
     The nav-bar logo in masthead.html is unaffected. -->
