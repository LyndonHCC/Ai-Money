# Render plan
Model seedance_2_5, mode omni_reference, 9:16, 4 s, 480p, audio off. Cost 12 credits (quoted earlier for the same setup). One clip, no reference clip attached.
Start image a6e5c765-8556-4ee8-b840-ace47f42d573 (pull). Image refs: 2ae7b502-1d23-4d8d-bc2b-792609ffed92 (run), b78dcbb1-2775-4a5b-9e64-64184f6419d3 (close-up), d869a2c0-a983-4649-a5bb-1e7ed253e414 (box).
After render: python3 tools/video_qa/qa.py hooks/reach-for-the-box_costco-cart-pov_ref.mp4 RENDER.mp4 jobs/reach-for-the-box_dicks/qa_1 ; read compare.png; target: steps/s 2.8 to 4.2, approach window about 1.0 to 2.0 s, smile >0.5 by about 2.0 s, laugh from about 2.8 s, no hard cuts, background stable. Group any fixes into one re-render. Upscale to 1080p only after it passes.
