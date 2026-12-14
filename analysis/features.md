# Feature timeline / Таймлайн фич

830 events of 259 features, taken from the texts of the 65 official build tags and the 39 unofficial render checkpoints (`builds/`, `unofficial/`), so it shows what those texts name; cuts of levels or monsters that the texts do not mention are not here. Dates are those of the change, or of the tag when the text gives none. / События фич из текстов 65 официальных билдов и 39 неофициальных чекпоинтов.

Legend / легенда: ● appears / появляется · ▲ grows / растёт · ◆ changes / переделка · ✖ removed / вырезано · ↺ restored / возвращено · ─ exists / существует. One cell = one quarter, 2002–2007.

## Contents / Содержание

- [render](#render)
- [engine](#engine)
- [AI/A-Life](#aia-life)
- [monsters](#monsters)
- [weapons](#weapons)
- [vehicles](#vehicles)
- [anomalies/artefacts](#anomaliesartefacts)
- [levels](#levels)
- [story/quests](#storyquests)
- [UI](#ui)
- [multiplayer](#multiplayer)
- [sound](#sound)
- [physics](#physics)
- [tools](#tools)
- [scripting](#scripting)
- [Cuts / Вырезанное](#cuts--вырезанное)

## render

```
                                   02  03  04  05  06  07  
Vegetation: grass                  ●▲─▲                    
R1 dynamic lights                  ●●●────●↺──●●           
Anisotropic filtering              ●────────●────●         
Render core architecture           ●─●◆◆─◆◆─●──◆◆          
Shader system                      ●▲●─●─◆●                
Post-process effects               ●──●────●───────●       
Particle system                     ●──●◆─◆▲◆──●           
Weather: rain                       ●────▲◆                
Lens flares                         ●────────────●         
HOM occlusion culling               ●▲●────────●           
R1 shadows                           ●─────▲               
LOD billboards                        ●────●─────●─●       
Terrain detail texturing              ●───────●───────●●   
Anti-aliasing                         ●─●▲──✖              
R2 shadow-map lights                  ●────●─●─●           
R2 deferred renderer                  ●─▲─◆●●●─●▲●●        
R2 bloom                               ●●───●              
Vegetation: trees                      ●─────●◆            
Anomaly post-process                   ●───◆               
R1 renderer                            ◆──◆─●              
R2 sun shadows                          ●────●▲────────●   
R2 point lights                         ●─↺──◆             
R2 bump and parallax mapping            ●─●●●────────●     
R2 spot lights                          ●                  
Sky, sun and clouds                     ●─◆─●─●─◆◆         
Weather system                           ●●●────●●▲▲─●─▲   
Weather: lightning                        ●                
Particle sprites                          ▲◆               
Glows                                      ●               
Wall marks                                 ●──◆────◆       
Portals and frustum culling                ▲────●─◆        
R2 hardware paths and fallbacks            ◆●◆●●───────◆   
R2 light culling                           ●─────────▲─●   
R2 hemisphere and GI lighting               ●─●───────▲    
Distortion effects                          ●              
R2 tone mapping                             ●─▲            
R2 translucent shadows                       ●             
Particle collisions                          ●             
Progressive meshes (VIPM)                    ●●            
R2 motion blur                                ●            
Render quality presets                         ●──●────●   
Particle system (old)                          ✖           
R2 cloud shadows                                ●          
Video playback (Theora)                          ●●        
xrParticles (old)                                  ✖       
```

**Vegetation: grass**
- 2002-01-15 ● [`build-1097`](../builds/build-1097.md): Detail objects (grass, small props) appear as a new subsystem with CDetailManager, slot cache, wind sway and distance fade, loaded from level.details. / Появляются объекты детализации (трава, мелкие предметы): CDetailManager, кэш слотов, покачивание от ветра и затухание по дистанции, данные берутся из level.details.
- 2002-06-01 ▲ [`build-1096`](../builds/build-1096.md): CDetailManager gets a vertex-shader path drawing detail objects as batched instances, used when vertex shaders 1.1 exist. / CDetailManager получает путь на вершинных шейдерах: детали рисуются пакетными инстансами, если есть вершинные шейдеры 1.1.
- 2002-11-12 ▲ [`build-1230`](../builds/build-1230.md): Grass wind moves from CPU to the vertex shader and the grass radius is much larger. / Ветер травы переносится с CPU в вершинный шейдер, радиус травы заметно увеличен.

**R1 dynamic lights**
- 2002-02-02 ● [`build-1097`](../builds/build-1097.md): CLightPPA per-pixel dynamic lights are introduced and used at once for muzzle flashes, replacing the old per-visual light selection. / Появляются попиксельные динамические источники света CLightPPA; их сразу используют для вспышек выстрелов, старый выбор света по визуалам удалён.
- 2002-04-01 ● [`no-1105`](../unofficial/no-1105.md): CBlender_LIGHT adds an additive light-map effect for LightPPA lights. / CBlender_LIGHT добавляет аддитивный эффект карты света для источников LightPPA.
- 2002-07-29 ● [`no-1139`](../unofficial/no-1139.md): CLightTrack tracks lights per object with smoothed energy and ambient and uploads up to 8 D3D lights per object. / CLightTrack отслеживает свет для каждого объекта со сглаженной энергией и ambient, передавая до 8 источников D3D.
- 2003-10-28 ● [`build-1580`](../builds/build-1580.md): R1 gets CLight_DB static lights and a new dynamic light manager (CLightR_Manager) for point and spot lights. / R1 получает CLight_DB со статическими источниками и новый менеджер динамического света CLightR_Manager для точечных и прожекторных.
- 2003-11-10 ● [`no-1595`](../unofficial/no-1595.md): R1 gets projective spot lights rendered as spot volumes, on a shared dsgraph. / R1 получает проективные прожекторные источники, рисуемые как объёмы, на общем dsgraph.
- 2003-11-27 ● [`build-1610`](../builds/build-1610.md): R1 gets phases for dynamic point and spot lights with projective spot shadows. / R1 получает фазы динамических точечных и прожекторных источников с проективными тенями.
- 2004-01-08 ● [`no-1834`](../unofficial/no-1834.md): R1 dynamic point lights are enabled with a ppalight shader and shadow-map style render_point. / В R1 включены динамические точечные источники с шейдером ppalight и render_point в стиле shadow map.
- 2004-01-26 ↺ [`build-1851`](../builds/build-1851.md): R1 per-pixel point lights (LightPPA) work again, with point-light passes in the blenders. / Попиксельные точечные источники R1 (LightPPA) снова работают, в блендерах появляются проходы точечного света.
- 2004-11-23 ● [`build-1971`](../builds/build-1971.md): R1 culls lights against the hierarchical occlusion map. / R1 отсекает источники света по иерархической карте окклюзии.
- 2005-03-15 ● [`no-2205-mar`](../unofficial/no-2205-mar.md): R1 fades dynamic lights by distance with r1_dlights_clip. / R1 затухает динамические источники по расстоянию через r1_dlights_clip.

**Anisotropic filtering**
- 2002-02-03 ● [`build-1098`](../builds/build-1098.md): Anisotropic filtering up to 16x and 2x multisample anti-aliasing in fullscreen are added. / Добавлены анизотропная фильтрация до 16x и 2x мультисэмплинг-сглаживание в полноэкранном режиме.
- 2004-04-03 ● [`no-1828`](../unofficial/no-1828.md): Anisotropic filtering is controlled by r__aniso_tf. / Анизотропная фильтрация управляется r__aniso_tf.
- 2005-08-25 ● [`no-2246`](../unofficial/no-2246.md): Anisotropic filtering is enabled in the R2 scene phase. / В фазе сцены R2 включена анизотропная фильтрация.

**Render core architecture**
- 2002-03-06 ● [`no-1102`](../unofficial/no-1102.md): The static renderer starts sorting geometry by state code, textures, matrices and constants with SSA ordering. / Статический рендерер начинает сортировать геометрию по состояниям, текстурам, матрицам и константам с упорядочиванием по SSA.
- 2002-07-08 ● [`build-1154`](../builds/build-1154.md): CRender_interface makes the renderer usable only through an abstract interface, groundwork for interchangeable renderers. / CRender_interface делает рендерер доступным только через абстрактный интерфейс — основа для сменных рендереров.
- 2002-12-17 ◆ [`build-1265`](../builds/build-1265.md): This is the last DirectX 8 build in the collection. / Это последний билд на DirectX 8 в коллекции.
- 2003-02-21 ◆ [`build-1465`](../builds/build-1465.md): The engine and tools move from D3D8 to D3D9 with vertex declarations and managed buffers. / Движок и инструменты переходят с D3D8 на D3D9: объявления вершин и управляемые буферы.
- 2003-07-16 ◆ [`no-1482`](../unofficial/no-1482.md): The shader system is rewritten around intrusive reference-counted resources (ref_shader, ref_geom, ref_rt) and CResourceManager. / Система шейдеров переписана на ресурсы с подсчётом ссылок (ref_shader, ref_geom, ref_rt) и CResourceManager.
- 2003-11-27 ◆ [`build-1610`](../builds/build-1610.md): The R1 scene graph is split into a shared R_dsgraph_structure used by R2 too. / Граф сцены R1 вынесен в общую R_dsgraph_structure, которой пользуется и R2.
- 2004-06-17 ● [`build-1842`](../builds/build-1842.md): Groundwork for resetting a lost D3D device is added and d3d9.dll is loaded at run time. / Закладывается основа сброса потерянного D3D-устройства, d3d9.dll грузится во время работы.
- 2005-02-04 ◆ [`no-2194`](../unofficial/no-2194.md): Geometry loads from level.geom/OGF_GCONTAINER, Fvisual splits into base and fast meshes and visual classes move into xrRender_R1 and R2. / Геометрия грузится из level.geom/OGF_GCONTAINER, Fvisual делится на базовую и быструю геометрию, классы визуалов переезжают в xrRender_R1 и R2.
- 2005-04-15 ◆ [`build-2205`](../builds/build-2205.md): Level geometry moves into level.geom and level.geomx with OGF_GCONTAINER, OGF_SWIDATA and OGF_FASTPATH chunks. / Геометрия уровня переезжает в level.geom и level.geomx с чанками OGF_GCONTAINER, OGF_SWIDATA и OGF_FASTPATH.

**Shader system**
- 2002-03-07 ● [`no-1102`](../unofficial/no-1102.md): A new shader system appears: CBlender classes compile into reference-counted CShader objects loaded from shaders.xr, replacing the fixed shader code. / Появляется новая система шейдеров: классы CBlender компилируются в CShader с подсчётом ссылок и загружаются из shaders.xr, вместо фиксированного кода.
- 2002-04-29 ▲ [`no-1125`](../unofficial/no-1125.md): Blenders for level materials LmBmmD, LaEmB and Lm(EbB) add lightmap, detail and environment-map texturing with 2/3+ stage paths. / Блендеры для материалов уровня LmBmmD, LaEmB и Lm(EbB) добавляют лайтмапу, детальную текстуру и карту окружения с путями для 2 и 3+ стадий.
- 2002-08-07 ● [`build-1154`](../builds/build-1154.md): Pixel shaders (CPS) become managed resources. / Пиксельные шейдеры (CPS) становятся управляемыми ресурсами.
- 2003-02-18 ● [`no-1485`](../unofficial/no-1485.md): The engine gets its own shader constant tables and HLSL pass binding, driving grass through the hardware path. / Движок получает собственные таблицы констант шейдеров и привязку HLSL-проходов; трава идёт через аппаратный путь.
- 2003-09-15 ◆ [`build-1537`](../builds/build-1537.md): R1 default, alpha-test and vertex-lit blenders switch from fixed-function stages to r1_lmap/r1_vert shaders. / Базовые блендеры R1 (обычный, alpha-test и вершинное освещение) переходят с фиксированного конвейера на шейдеры r1_lmap/r1_vert.
- 2003-11-27 ● [`build-1610`](../builds/build-1610.md): Shaders start being described in Lua; shader elements are compiled by Lua functions next to C++ blenders. / Шейдеры начинают описываться на Lua: элементы шейдеров компилируются функциями Lua рядом с блендерами на C++.

**Post-process effects**
- 2002-03-18 ● [`no-1105`](../unofficial/no-1105.md): CRenderTarget renders the scene to an off-screen texture and draws it back through screen shaders with blur and gray controls. / CRenderTarget рендерит сцену в текстуру и выводит её через экранные шейдеры с управлением размытием и серым цветом.
- 2002-12-06 ● [`build-1254`](../builds/build-1254.md): A film-grain noise post-process pass and postprocess_base parameters appear. / Появляются проход шума плёночного зерна и параметры постобработки postprocess_base.
- 2004-02-03 ▲ [`build-1828`](../builds/build-1828.md): Post-processing gets base, gray and add colours that Lua post-process effectors can drive. / Постпроцесс получает базовый, серый и добавочный цвета, которыми управляют Lua-эффекторы.
- 2004-02-24 ● [`build-1849`](../builds/build-1849.md): Hits from shots trigger a post-process effect with blur, gray and noise, and monster attacks shake the camera. / Попадания вызывают постпроцесс-эффект с размытием, серым и шумом, атаки монстров трясут камеру.
- 2006-03-16 ● [`build-2571`](../builds/build-2571.md): CPostprocessAnimator plays .ppe effects through level.add_pp_effector. / CPostprocessAnimator проигрывает эффекты .ppe через level.add_pp_effector.

**Particle system**
- 2002-04-10 ● [`no-1105`](../unofficial/no-1105.md): The first CPSVisual particle sprite batching appears. / Появляется первая пакетная отрисовка спрайтов частиц CPSVisual.
- 2003-03-05 ● [`build-1465`](../builds/build-1465.md): A particle system based on McAllister's particle API and particle groups in the editor appear. / Появляется система частиц на основе API Макаллистера и группы частиц в редакторе.
- 2003-04-05 ◆ [`build-1469`](../builds/build-1469.md): The particle API becomes its own xrParticles project with static level particles (level.ps_static). / API частиц выделено в проект xrParticles; появляются статические частицы уровня (level.ps_static).
- 2003-10-06 ◆ [`build-1558`](../builds/build-1558.md): Particle effects and groups move into xrRender_R1 and xrRender_R2. / Эффекты и группы частиц переезжают в xrRender_R1 и xrRender_R2.
- 2004-01-26 ▲ [`build-1851`](../builds/build-1851.md): ParticleAction becomes an exported class, effects gain editor data and the Particle Editor gets a domain editor. / ParticleAction становится экспортируемым классом, эффекты получают данные редактора, а Particle Editor - редактор доменов.
- 2004-05-08 ◆ [`build-1833`](../builds/build-1833.md): A new particle library (xrParticles) with turbulence and child effects replaces the old one. / Новая библиотека частиц (xrParticles) с турбулентностью и дочерними эффектами заменяет старую.
- 2005-01-22 ● [`build-2212`](../builds/build-2212.md): Particles can update on a second thread (mt_particles). / Частицы могут обновляться во втором потоке (mt_particles).

**Weather: rain**
- 2002-05-19 ● [`build-1114`](../builds/build-1114.md): Rain (CEffect_Rain) appears with collision against a dynamic height map. / Появляется дождь (CEffect_Rain) с коллизиями по динамической карте высот.
- 2003-09-15 ▲ [`build-1537`](../builds/build-1537.md): CEffect_Rain with drops, splashes and sound appears as the first rain. / Появляется первый дождь CEffect_Rain с каплями, брызгами и звуком.
- 2003-12-19 ◆ [`build-1632`](../builds/build-1632.md): CEffect_Rain is rewritten with drops wrapping around the camera in a cylinder and ray-picked against the level. / CEffect_Rain переписан: капли оборачиваются вокруг камеры в цилиндре и проверяются лучами по уровню.

**Lens flares**
- 2002-05-19 ● [`build-1114`](../builds/build-1114.md): Lens flares (CLensFlare) are added to the renderer. / В рендерер добавлены блики объектива (CLensFlare).
- 2005-09-13 ● [`no-2265`](../unofficial/no-2265.md): R2 draws lens flares in the bloom phase with FP16 blending. / R2 рисует блики линз в фазе bloom с FP16-смешиванием.

**HOM occlusion culling**
- 2002-06-01 ● [`build-1096`](../builds/build-1096.md): Software occlusion culling begins with occRasterizer, a 64x64 depth buffer with a depth pyramid. / Начинается программная отсечка по загораживанию: occRasterizer растеризует окклюдеры в буфер глубины 64×64 с пирамидой глубины.
- 2002-06-14 ▲ [`no-1109`](../unofficial/no-1109.md): CHOM loads level.hom, rasterizes occluders into a depth pyramid and tests static visuals and detail slots; old per-object occluders are removed. / CHOM загружает level.hom, растеризует окклюдеры в пирамиду глубины и проверяет статические визуалы и слоты деталей; старые окклюдеры объектов удалены.
- 2002-08-28 ▲ [`build-1154`](../builds/build-1154.md): HOM becomes CHOM rasterising level.hom occluders every frame and testing static visuals, details and portals; the old occluder system is removed. / HOM становится CHOM: окклюдеры level.hom растеризуются каждый кадр, проверяются статика, детали и порталы; старая система окклюдеров удалена.
- 2002-11-15 ● [`build-1233`](../builds/build-1233.md): A depth pre-pass warms the Z-buffer with HOM occluder triangles. / Предварительный проход глубины заполняет Z-буфер треугольниками окклюдеров HOM.
- 2005-01-22 ● [`build-2212`](../builds/build-2212.md): R1 gets a pool of D3D9 occlusion queries for hardware occlusion of glows and objects. / R1 получает пул окклюжн-запросов D3D9 для аппаратной окклюзии свечений и объектов.
- 2005-03-15 ▲ [`no-2205-mar`](../unofficial/no-2205-mar.md): HOM occluder triangles are sorted by their centers and statistics are shown in debug. / Треугольники окклюдеров HOM сортируются по центрам, статистика показывается в отладке.

**R1 shadows**
- 2002-07-26 ● [`no-1121`](../unofficial/no-1121.md): CLightShadows renders dynamic casters into shadow slots and projects blurred shadows over static geometry. / CLightShadows рендерит динамические объекты в слоты теней и проецирует размытые тени на статическую геометрию.
- 2002-08-13 ◆ [`no-1139`](../unofficial/no-1139.md): CLightShadows becomes CLightProjector with a 512x512 projector target and CBlender_Model. / CLightShadows превращается в CLightProjector с целью проекции 512×512 и блендером CBlender_Model.
- 2004-02-10 ▲ [`build-1835`](../builds/build-1835.md): The R1 light projector caches projected shadows per receiver, raising a demo benchmark from 45.2 to 61.8. / Проектор света R1 кэширует проецируемые тени по приёмникам, бенчмарк демо растёт с 45.2 до 61.8.
- 2004-02-19 ▲ [`build-1844`](../builds/build-1844.md): R1 shadows are cached for 30 seconds and glows become camera-facing world-space quads. / Тени R1 кэшируются на 30 секунд, свечения становятся мировыми квадами, смотрящими в камеру.

**LOD billboards**
- 2002-10-02 ● [`no-1189`](../unofficial/no-1189.md): FLOD visuals draw billboard LODs picked by camera direction and fade by distance. / Визуалы FLOD рисуют билборд-LOD, выбираемые по направлению камеры, с плавным переходом по дистанции.
- 2002-11-12 ▲ [`build-1230`](../builds/build-1230.md): The level compiler builds 8-sided billboards for distant objects and the renderer batches and cross-fades them. / Компилятор уровней строит 8-сторонние билборды для дальних объектов, рендерер пакетирует их и плавно смешивает.
- 2004-02-09 ● [`build-1834`](../builds/build-1834.md): The Level Editor builds a LOD texture for the level. / Level Editor строит LOD-текстуру уровня.
- 2005-07-27 ● [`build-2217`](../builds/build-2217.md): R1 and R2 cross-fade two LOD billboard facets. / R1 и R2 плавно смешивают две грани LOD-билбордов.
- 2006-03-07 ● [`no-2562`](../unofficial/no-2562.md): The r_pixel_calculator tool with the build_ssa command computes per-visual LOD coefficients. / Инструмент r_pixel_calculator с командой build_ssa считает коэффициенты LOD для каждого визуала.

**Terrain detail texturing**
- 2002-10-04 ● [`no-1212`](../unofficial/no-1212.md): Detail texturing is added with a detail texture matrix and per-base-texture detail, with a lod1 shader for distant visuals. / Добавлено детальное текстурирование: матрица детальной текстуры, детальная текстура на базовую и шейдер lod1 для дальних объектов.
- 2004-10-19 ● [`build-1936`](../builds/build-1936.md): A new detail-map blender (BmmD) gets an R2 deferred path. / Новый блендер деталь-карт (BmmD) получает отложенный путь в R2.
- 2006-11-11 ● [`no-2689`](../unofficial/no-2689.md): R2 terrain blender gains R/G/B/A detail textures with their own detail normal-map samplers. / Блендер ландшафта R2 получает четыре детальные текстуры R/G/B/A с собственными сэмплерами нормалей.
- 2007-01-25 ● [`build-2945`](../builds/build-2945.md): CBlender_BmmD four-layer terrain blender with ttNormalMap and ttTerrain texture types. / Четырёхслойный блендер ландшафта CBlender_BmmD с типами текстур ttNormalMap и ttTerrain.

**Anti-aliasing**
- 2002-11-12 ● [`build-1230`](../builds/build-1230.md): Supersampling up to 2x target size is added. / Добавлен суперсэмплинг до 2× размера цели.
- 2003-05-19 ● [`no-1490-may`](../unofficial/no-1490-may.md): R2 combine phase gets an edge-detecting anti-aliasing pass controlled by r2_aa. / В фазе combine R2 появляется сглаживание по краям с флагом r2_aa.
- 2003-07-15 ▲ [`build-1475`](../builds/build-1475.md): R2 gets an edge-detecting anti-aliasing pass (r2_aa). / В R2 добавлен проход сглаживания по краям (r2_aa).
- 2004-06-25 ✖ [`build-1850`](../builds/build-1850.md): Antialiasing is removed from device creation. / Антиалиасинг убран из создания устройства.

**R2 shadow-map lights**
- 2002-12-06 ● [`build-1254`](../builds/build-1254.md): A shadow-map light prototype (CLight_rSM) is added. / Добавлен прототип источника света с shadow map (CLight_rSM).
- 2004-02-19 ● [`build-1844`](../builds/build-1844.md): Trees get shadow passes in R2. / Деревья получают теневые проходы в R2.
- 2004-02-24 ● [`build-1849`](../builds/build-1849.md): A Practical Perspective Shadow Maps demo is added to TestBed. / В TestBed добавлена демо Practical Perspective Shadow Maps.
- 2004-03-24 ● [`no-1849`](../unofficial/no-1849.md): Spot shadow maps are placed in an atlas viewport and portals and lights get scissor rectangles in R1/R2. / Карты теней прожекторов размещаются в атласе, у порталов и источников света появляются scissor-прямоугольники в R1/R2.
- 2004-09-06 ● [`build-1893`](../builds/build-1893.md): R2 packs spot shadow maps into a shared atlas and point lights use the same shadowed-light list as spots. / R2 упаковывает карты теней прожекторов в общий атлас, точечные источники используют тот же список теневых, что и прожекторы.
- 2004-09-30 ● [`build-1917`](../builds/build-1917.md): Light passes get jittered shadow sampling (-sjitter) and shadow-map pool size is set with -smapNNNN. / Световые проходы получают джиттер выборки теней (-sjitter), размер пула теневых карт задаётся -smapNNNN.
- 2005-02-15 ● [`no-2205-feb`](../unofficial/no-2205-feb.md): R2 loads alternative geometry from level.geomx and renders the OGF_FASTPATH fast mesh in the shadow-map phase. / R2 грузит альтернативную геометрию из level.geomx и рисует быстрый меш OGF_FASTPATH в фазе теневых карт.

**R2 deferred renderer**
- 2002-12-18 ● [`no-1277`](../unofficial/no-1277.md): The xray2render test bed prototypes a DX9 deferred renderer with a multi-render-target G-buffer, light accumulator and shadow-map directional light. / Тестовый стенд xray2render прототипирует отложенный рендерер DX9: G-буфер на нескольких целях, накопитель света и направленный свет с shadow map.
- 2003-04-01 ▲ [`no-1468-apr`](../unofficial/no-1468-apr.md): xrRender_R2 DLL is created next to R1 and draws a G-buffer of position, normal and colour. / DLL xrRender_R2 создана рядом с R1 и рисует G-буфер из позиции, нормали и цвета.
- 2003-04-07 ▲ [`build-1469`](../builds/build-1469.md): xrRender_R2.dll is chosen by -r2 and grows into a working renderer with sun and point-light shadows, bump mapping and bloom. / xrRender_R2.dll включается ключом -r2 и вырастает в рабочий рендерер с тенями солнца и точечных источников, бампом и блумом.
- 2003-12-03 ◆ [`build-1616`](../builds/build-1616.md): R2 drops its own scene graph for the shared one and shaders lose r1_/r2_ prefixes. / R2 отказывается от собственного графа сцены в пользу общего, шейдеры теряют префиксы r1_/r2_.
- 2003-12-16 ▲ [`build-1629`](../builds/build-1629.md): R2 light accumulation is reworked with an FP16 colour target and point and spot lights back on. / Накопление света в R2 переработано: цель цвета FP16, точечные и прожекторные источники снова включены.
- 2003-12-24 ▲ [`no-1640`](../unofficial/no-1640.md): R2 light pipeline is restructured with accum_mask/accum_volume spot accumulation and separate point and spot lists. / Конвейер света R2 перестроен: накопление прожекторов через accum_mask/accum_volume и раздельные списки точечных и прожекторных.
- 2004-01-15 ● [`no-1844`](../unofficial/no-1844.md): R2 gets a non-NV3x G-buffer path that packs depth into render targets and rebuilds position in a decompress phase. / R2 получает путь G-буфера для не-NV3x: глубина упаковывается в цели рендера, позиция восстанавливается в фазе decompress.
- 2004-01-26 ▲ [`build-1851`](../builds/build-1851.md): R2 gets shadowed and unshadowed point and spot light lists, shadow maps, an encoded G-buffer and a non-NV3x decompression path. / R2 получает списки теневых и нетеневых точечных и прожекторных источников, карты теней, кодированный G-буфер и путь распаковки для карт не NV3x.
- 2004-02-19 ● [`build-1844`](../builds/build-1844.md): R2 depth goes to its own R32F render target (rt_Depth). / Глубина в R2 пишется в отдельную цель R32F (rt_Depth).
- 2004-04-03 ● [`no-1828`](../unofficial/no-1828.md): A per-light material lookup volume texture gives Oren-Nayar diffuse. / Объёмная текстура поиска материалов для каждого света даёт диффузное освещение Орена-Наяра.
- 2004-04-15 ● [`no-1840`](../unofficial/no-1840.md): Emissive geometry (bEmissive shader flag) is written to the stencil in R2. / Эмиссивная геометрия (флаг шейдера bEmissive) записывается в трафарет в R2.
- 2004-05-08 ▲ [`build-1833`](../builds/build-1833.md): R2 gets light occlusion queries, scissors, shadow atlas, bloom, HDR tone mapping, distortion, emissive surfaces and an emap pass. / R2 получает окклюжн-запросы света, scissor, атлас теней, bloom, HDR-тонмаппинг, дисторшн, эмиссивные поверхности и проход emap.
- 2004-09-06 ● [`build-1893`](../builds/build-1893.md): R2 gets wall marks and a particle blender. / R2 получает следы на стенах и блендер частиц.
- 2004-09-30 ◆ [`build-1917`](../builds/build-1917.md): The decompress pass and the non-FP16 path are removed from R2. / Из R2 удалены проход распаковки и путь без FP16.
- 2005-02-15 ● [`no-2205-feb`](../unofficial/no-2205-feb.md): R2 gets an optional Z-fill pass (r2_zfill). / R2 получает необязательный проход Z-fill (r2_zfill).
- 2005-04-15 ▲ [`build-2205`](../builds/build-2205.md): R2 gets a Z-prefill and a fast shadow-map path. / R2 получает Z-prefill и быстрый путь теневых карт.
- 2005-08-25 ● [`no-2246`](../unofficial/no-2246.md): R2 gets a separate post-process phase and the r2_sun_lumscale_amb scale for sun ambient. / R2 получает отдельную фазу постобработки и масштаб r2_sun_lumscale_amb для амбиента от солнца.
- 2005-12-22 ● [`no-2365`](../unofficial/no-2365.md): R2 gets a render_menu path with its own target and shader. / R2 получает путь render_menu с собственным целевым буфером и шейдером.

**R2 bloom**
- 2003-01-09 ● [`no-1476`](../unofficial/no-1476.md): The test bed gets tangent-space bump mapping, gloss and a bloom chain with Gaussian filter. / Тестовый стенд получает бампмаппинг в касательном пространстве, глянец и цепочку блума с фильтром Гаусса.
- 2003-04-25 ● [`no-1490-apr`](../unofficial/no-1490-apr.md): R2 gets a separate bloom pipeline with Gaussian filter passes and a threshold. / R2 получает отдельный конвейер блума с проходами фильтра Гаусса и порогом.
- 2004-04-03 ● [`no-1828`](../unofficial/no-1828.md): A fast bloom filter with gauss/bilinear kernels and r2_ls_bloom_speed lands. / Появляется быстрый bloom-фильтр с ядрами gauss/bilinear и параметром r2_ls_bloom_speed.

**Vegetation: trees**
- 2003-03-05 ● [`build-1465`](../builds/build-1465.md): Trees (FTreeVisual) with a wind vertex shader appear. / Появляются деревья (FTreeVisual) с вершинным шейдером ветра.
- 2004-08-09 ● [`build-1865`](../builds/build-1865.md): Vegetation sways with the weather wind. / Растительность качается от ветра погоды.
- 2004-10-18 ◆ [`build-1935`](../builds/build-1935.md): Trees render as dynamic visuals in R2. / Деревья в R2 рисуются как динамические визуалы.

**Anomaly post-process**
- 2003-03-05 ● [`build-1465`](../builds/build-1465.md): Anomaly post-processing with double vision, noise and blur appears. / Появляется постобработка аномалий: двоение, шум и размытие.
- 2004-02-19 ◆ [`build-1844`](../builds/build-1844.md): Anomalies, monster attacks and explosions use post-process effects described in config instead of hard-coded calls. / Аномалии, атаки монстров и взрывы используют постпроцесс-эффекты из конфига вместо жёстко заданных вызовов.

**R1 renderer**
- 2003-03-27 ◆ [`build-1469`](../builds/build-1469.md): xrRender_R1.dll takes the static renderer, details, portals, HOM, glows and wallmarks out of the exe. / xrRender_R1.dll забирает из exe статический рендерер, детали, порталы, HOM, свечения и следы.
- 2003-03-27 ◆ [`no-1488`](../unofficial/no-1488.md): The static renderer moves out of XR_3DA into the xrRender_R1 DLL behind IRender interfaces. / Статический рендерер выносится из XR_3DA в DLL xrRender_R1 за интерфейсами IRender.
- 2003-10-06 ◆ [`build-1558`](../builds/build-1558.md): R1 drops the D3D fixed-function lighting path. / R1 отказывается от фиксированного D3D-освещения.
- 2004-06-10 ● [`no-1835`](../unofficial/no-1835.md): R1 skeletal models can be skinned in vertex shaders with 1W/2W render modes. / Скелетные модели R1 можно скиннить в вершинных шейдерах в режимах 1W/2W.
- 2004-06-17 ▲ [`build-1842`](../builds/build-1842.md): Hardware skinning in R1 puts bone matrices in shader constants. / Аппаратный скиннинг в R1 передаёт матрицы костей в константах шейдера.

**R2 sun shadows**
- 2003-04-08 ▲ [`build-1469`](../builds/build-1469.md): R2 sun shadows use a 1024x1024 R32F shadow map and an animated sun. / Тени солнца в R2 используют shadow map 1024×1024 R32F и анимированное солнце.
- 2003-04-10 ● [`no-1479`](../unofficial/no-1479.md): R2 gets a working sun shadow map with jittered PCF filtering. / В R2 появляется рабочая теневая карта солнца с фильтрацией PCF с джиттером.
- 2004-07-16 ● [`no-1841`](../unofficial/no-1841.md): A standalone TestBed SunShadow application prototypes light-space perspective shadow maps for the sun. / Отдельное приложение TestBed SunShadow прототипирует перспективные теневые карты в пространстве света для солнца.
- 2004-10-18 ▲ [`build-1935`](../builds/build-1935.md): Sun shadows get a clipped receiver box, a separate near cascade and separate depth bias for near and far. / Тени солнца получают обрезанный бокс приёмника, отдельный ближний каскад и раздельные смещения глубины.
- 2004-11-16 ▲ [`build-1964`](../builds/build-1964.md): R2 gets filtered sun light, separate near and far sun passes and a global material override. / R2 получает фильтрованный солнечный свет, раздельные ближний и дальний проходы солнца и глобальное переопределение материала.
- 2007-01-06 ● [`no-2926`](../unofficial/no-2926.md): R2 gets r2_sun_static and unified r__tf_aniso, with VTF required for tonemap. / R2 получает r2_sun_static и единый r__tf_aniso, для тонмаппинга требуется VTF.

**R2 point lights**
- 2003-04-15 ▲ [`build-1469`](../builds/build-1469.md): R2 point lights with cube shadow maps are drawn as stencil-masked light volumes. / Точечные источники R2 с кубическими картами теней рисуются как объёмы света со стенсил-маской.
- 2003-04-19 ● [`no-1479`](../unofficial/no-1479.md): Point lights in R2 use cube shadow maps and stencil-masked sphere volumes. / Точечные источники R2 используют кубические карты теней и сферические объёмы со стенсил-маской.
- 2003-12-16 ↺ [`build-1629`](../builds/build-1629.md): Directional, point and spot accumulation are re-enabled after experiments with them switched off, and static point lights cast shadows. / Направленное, точечное и прожекторное накопление включены снова после экспериментов с отключением; статические точечные источники отбрасывают тени.
- 2003-12-19 ● [`build-1632`](../builds/build-1632.md): R2 light accumulation uses an attenuation texture. / Накопление света R2 использует текстуру затухания.
- 2004-09-24 ◆ [`build-1911`](../builds/build-1911.md): R2 draws partial point lights through a sphere-part volume and picks the shadow-map size per light. / R2 рисует частичные точечные источники через объём части сферы и выбирает размер карты теней для каждого света.

**R2 bump and parallax mapping**
- 2003-04-21 ● [`no-1490-apr`](../unofficial/no-1490-apr.md): R2 gets bump-mapped materials from _bump textures with a tangent basis computed in xrLC and a material lookup texture for specular. / R2 получает бампмаппинг по текстурам _bump с касательным базисом из xrLC и текстурой поиска материала для бликов.
- 2003-12-19 ● [`build-1632`](../builds/build-1632.md): When no _bump texture exists, a normal map is built from the base texture and R2 always uses the bump pass. / Если текстуры _bump нет, карта нормалей строится по базовой текстуре, R2 всегда использует бамп-проход.
- 2004-01-26 ◆ [`build-1851`](../builds/build-1851.md): Bump maps are packed as DXT5 normal maps with gloss, built per mip level. / Бамп-карты упаковываются как нормал-карты DXT5 с глянцем, строятся для каждого mip-уровня.
- 2004-02-19 ● [`build-1844`](../builds/build-1844.md): Parallax mapping arrives with an extra _bumpX height texture and an r2_parallax_h console variable. / Появляется параллакс-маппинг с дополнительной текстурой высоты _bumpX и консольной переменной r2_parallax_h.
- 2004-04-15 ● [`no-1840`](../unofficial/no-1840.md): An experimental elevation-map pass renders static visuals near the camera in slices (PHASE_EMAP, -emap switch). / Экспериментальный проход карты высот рисует статичные визуалы около камеры слоями (PHASE_EMAP, ключ -emap).
- 2006-08-21 ● [`build-2607`](../builds/build-2607.md): The r2_gloss_factor console variable (0 to 10) is added to both renderers. / В оба рендерера добавлена консольная переменная r2_gloss_factor (0–10).

**R2 spot lights**
- 2003-04-30 ▲ [`build-1469`](../builds/build-1469.md): R2 spot lights with projected textures and unshadowed point lights arrive. / В R2 появляются прожекторы с проецируемыми текстурами и точечные источники без теней.
- 2003-04-30 ● [`no-1490-apr`](../unofficial/no-1490-apr.md): Spot lights with their own shadow-map phase and unshadowed point lights are added to R2. / В R2 добавлены прожекторные источники со своей фазой shadow map и неотбрасывающие тени точечные.
- 2003-05-12 ▲ [`build-1472`](../builds/build-1472.md): R2 spot lights are drawn as cone volumes with projected textures and lights are tied to sectors. / Прожекторы R2 рисуются как конусные объёмы с проецируемыми текстурами, источники привязаны к секторам.

**Sky, sun and clouds**
- 2003-04-30 ● [`no-1490-apr`](../unofficial/no-1490-apr.md): The sky is rendered in its own phase and composed in a second combine pass. / Небо рендерится в отдельной фазе и компонуется во втором проходе combine.
- 2003-12-03 ◆ [`build-1616`](../builds/build-1616.md): The sun becomes environment-driven and CLightTrack traces sun visibility. / Солнце становится управляемым окружением, CLightTrack трассирует видимость солнца.
- 2004-04-28 ● [`no-1853`](../unofficial/no-1853.md): R2 draws the skybox in the combine phase. / R2 рисует скайбокс в фазе combine.
- 2004-10-08 ● [`build-1925`](../builds/build-1925.md): The deferred renderer gets a sun light with its own shadow maps after trying light-space perspective and trapezoidal shadow maps. / Отложенный рендер получает солнце с собственными теневыми картами после опытов с перспективными теневыми картами в пространстве света и трапецеидальными.
- 2005-04-25 ◆ [`build-2215`](../builds/build-2215.md): The sky is rebuilt: clouds get their own hemisphere dome with a separate clouds shader, colour and two wind directions. / Небо перестроено: у облаков появился собственный полусферический купол с отдельным шейдером, цветом и двумя направлениями ветра.
- 2005-09-13 ◆ [`no-2265`](../unofficial/no-2265.md): Two sky textures ($user$sky0/1) are bound with blend weight passed in ambient alpha. / Две текстуры неба ($user$sky0/1) подключаются с весом смешивания в альфе ambient.

**Weather system**
- 2003-09-15 ● [`build-1537`](../builds/build-1537.md): Weather becomes interpolated CEnvDescriptor environments with a sky cube. / Погода становится набором интерполируемых окружений CEnvDescriptor со скайбоксом.
- 2003-10-06 ▲ [`build-1558`](../builds/build-1558.md): Weather moves into environment.ltx with hourly presets, sky cubes, wind, sun and moon lens flares and night settings. / Погода переезжает в environment.ltx: почасовые пресеты, скайкубы, ветер, блики солнца и луны, ночные настройки.
- 2003-10-28 ▲ [`build-1580`](../builds/build-1580.md): A full 24-hour weather cycle with sunrises and nights and own environment time appears. / Появляется полный 24-часовой цикл погоды с рассветами и ночами и собственным временем окружения.
- 2003-11-27 ● [`build-1610`](../builds/build-1610.md): A sarkofag weather preset and hourly presets for the whole day appear. / Появляется погодный пресет «саркофаг» и почасовые пресеты на весь день.
- 2004-02-09 ● [`build-1834`](../builds/build-1834.md): A new 24-hour weather schedule is added. / Добавлено новое суточное 24-часовое расписание погоды.
- 2005-04-25 ● [`build-2215`](../builds/build-2215.md): CEnvAmbient plays ambient sounds and particles around the camera, configured in env_ambient.ltx, flares.ltx and thunderbolt.ltx. / CEnvAmbient проигрывает фоновые звуки и частицы вокруг камеры; конфиги погоды разделены на env_ambient.ltx, flares.ltx и thunderbolt.ltx.
- 2005-09-13 ● [`no-2265`](../unofficial/no-2265.md): R2 combine phase uses CEnvDescriptorMixer for weather blending. / Фаза combine в R2 использует CEnvDescriptorMixer для смешивания погоды.
- 2005-10-25 ▲ [`build-2307`](../builds/build-2307.md): Weather gains the mrachno, fog, surge and Pripyat sets and the "stancia" thunderbolts. / Погода получает наборы mrachno, туман, выброс и Припять и молнии «stancia».
- 2006-03-16 ▲ [`build-2571`](../builds/build-2571.md): Weather descriptors get fog_distance, with new rain, Yantar, radar and surge weathers. / Дескрипторы погоды получают fog_distance; добавлены новые погоды: дождь, Янтарь, радар и выброс.
- 2006-08-02 ◆ [`build-2588`](../builds/build-2588.md): Weather schedules leave environment.ltx for weather_default.ltx and weather_mp.ltx, then Sarkofag, Pripyat and indoor files. / Расписания погоды переезжают из environment.ltx в weather_default.ltx и weather_mp.ltx, затем в файлы Саркофага, Припяти и помещений.
- 2006-08-02 ● [`build-2588`](../builds/build-2588.md): indoor and indoor_x18 weathers are added for underground levels. / Добавляются погоды indoor и indoor_x18 для подземных уровней.
- 2006-08-21 ▲ [`build-2607`](../builds/build-2607.md): weather_test.ltx cycles through presets ;01 to ;24 and tuned values go into weather_default.ltx. / weather_test.ltx проходит через пресеты ;01–;24, а настроенные значения переносятся в weather_default.ltx.
- 2007-01-25 ▲ [`build-2945`](../builds/build-2945.md): weather_radar.ltx, the mapscreen weather and weather_stancia.ltx are added. / Добавлены weather_radar.ltx, погода mapscreen и weather_stancia.ltx.

**Weather: lightning**
- 2003-10-28 ● [`build-1580`](../builds/build-1580.md): Lightning (CEffect_Thunderbolt) with thunder and a storm preset appears. / Появляются молнии (CEffect_Thunderbolt) с громом и пресетом грозы.

**Particle sprites**
- 2003-12-19 ▲ [`build-1632`](../builds/build-1632.md): Particles get velocity scale and elliptical sprites. / Частицы получают масштаб по скорости и эллиптические спрайты.
- 2004-02-04 ◆ [`build-1829`](../builds/build-1829.md): Effect sprites are switched from screen-space to world-space quads and switched back the same day. / Спрайты эффектов переведены из экранных в мировые квады и в тот же день возвращены обратно.

**Glows**
- 2004-01-09 ● [`no-1834`](../unofficial/no-1834.md): IRender_Glow is added to the render interface and CGlow implements it in R1. / В интерфейс рендерера добавлен IRender_Glow, в R1 его реализует CGlow.
- 2004-01-26 ● [`build-1851`](../builds/build-1851.md): Glows (IRender_Glow) are used by torches and hanging lamps. / Свечения (IRender_Glow) используются факелами и подвесными лампами.
- 2004-02-09 ▲ [`build-1834`](../builds/build-1834.md): R1 glows can be directional and fade near the camera. / Свечения R1 могут быть направленными и затухают вблизи камеры.

**Wall marks**
- 2004-02-03 ● [`build-1828`](../builds/build-1828.md): Blood marks are added. / Добавлены следы крови.
- 2004-11-16 ▲ [`build-1964`](../builds/build-1964.md): Wall marks are split into static and skeleton marks and bullets leave marks on characters. / Следы на стенах разделены на статические и скелетные, пули оставляют следы на персонажах.
- 2004-12-30 ◆ [`build-2008`](../builds/build-2008.md): R1 and R2 group wallmarks by shader and draw static ones in batches. / R1 и R2 группируют следы по шейдерам и рисуют статические пакетами.
- 2006-01-11 ◆ [`no-2566`](../unofficial/no-2566.md): Wallmarks become a first-class shader class drawn in their own pass in R1 and R2. / Следы на стенах становятся отдельным классом шейдеров и рисуются в собственном проходе в R1 и R2.

**Portals and frustum culling**
- 2004-02-10 ▲ [`build-1835`](../builds/build-1835.md): Frustum plane tests are optimised and IRender::add_Occluder is added as a first occluder hook. / Тесты плоскостей фрустума оптимизированы, добавлен IRender::add_Occluder как первый хук окклюдеров.
- 2005-04-25 ● [`build-2215`](../builds/build-2215.md): Portals fade out instead of popping in both renderers. / Порталы плавно угасают вместо резкого пропадания в обоих рендерерах.
- 2005-12-22 ◆ [`no-2365`](../unofficial/no-2365.md): Portal traversal is reworked with averaged portal normals and a precise-portals option. / Обход порталов переработан: усреднённые нормали порталов и опция точных порталов.

**R2 hardware paths and fallbacks**
- 2004-02-19 ◆ [`build-1844`](../builds/build-1844.md): The NV3x MET path is removed from R2. / Путь NV3x (MET) удалён из R2.
- 2004-06-17 ● [`build-1842`](../builds/build-1842.md): The first shader-model-3 switch appears in R2. / В R2 появляется первый переключатель шейдерной модели 3.
- 2004-09-30 ◆ [`build-1917`](../builds/build-1917.md): R2 requires multiple render targets, D24X8 shadow maps and FP16 filtering and blending, and refuses to run without them. / R2 требует множественные цели рендера, теневые карты D24X8 и FP16-фильтрацию и блендинг и отказывается работать без них.
- 2004-11-16 ● [`build-1964`](../builds/build-1964.md): An -r4xx mode emulates ATI R4xx hardware, and R2 no longer requires hardware shadow maps but needs 256 pixel-shader instructions. / Режим -r4xx эмулирует железо ATI R4xx, R2 больше не требует аппаратных теневых карт, но требует 256 инструкций пиксельного шейдера.
- 2005-01-28 ◆ [`build-2218`](../builds/build-2218.md): R2 deferred blenders get separate high- and low-quality paths chosen by screen-space distance. / Отложенные блендеры R2 получают раздельные пути высокого и низкого качества по экранному расстоянию.
- 2005-01-28 ● [`build-2218`](../builds/build-2218.md): R2 checks for pixel shader 2.0 and three render targets, and the engine falls back to R1 if R2 fails to load. / R2 проверяет пиксельные шейдеры 2.0 и три цели рендера, движок откатывается на R1, если R2 не загрузился.
- 2007-01-25 ◆ [`build-2945`](../builds/build-2945.md): R2 becomes selectable in the options menu after a hardware test (xrRender_test_hw), later as a renderer drop-down. / R2 выбирается в меню настроек после проверки железа (xrRender_test_hw), позже через выпадающий список рендерера.

**R2 light culling**
- 2004-03-24 ● [`no-1849`](../unofficial/no-1849.md): R2 light volumes use occlusion queries (r2_occlusion.cpp, -no_occq switch). / Объёмы света R2 используют окклюжн-запросы (r2_occlusion.cpp, ключ -no_occq).
- 2006-08-18 ▲ [`build-2604`](../builds/build-2604.md): R2 queries a sphere around the camera to add lights that touch it through a portal. / R2 запрашивает сферу вокруг камеры, чтобы добавлять источники света, касающиеся её через портал.
- 2007-01-06 ● [`no-2926`](../unofficial/no-2926.md): Spot lights are scaled by LOD, tested against HOM, and r2_slight_fade controls light LOD. / Прожекторы масштабируются по LOD, тестируются по HOM, r2_slight_fade управляет LOD света.

**R2 hemisphere and GI lighting**
- 2004-04-03 ● [`no-1828`](../unofficial/no-1828.md): R2 gets global-illumination photons and a REFLECTED light type (r2_gi). / R2 получает фотоны глобального освещения и тип света REFLECTED (r2_gi).
- 2004-10-18 ● [`build-1935`](../builds/build-1935.md): xrLC writes a second hemisphere lightmap that R2 samples, and the sky gets small environment cube maps. / xrLC пишет вторую полусферическую карту освещения, которую читает R2, у неба появляются малые кубические карты окружения.
- 2006-12-09 ▲ [`no-2717`](../unofficial/no-2717.md): Object light tracking is reworked with r2_dhemi_count, r2_dhemi_scale and r2_dhemi_smooth. / Трекинг освещения объектов переработан: r2_dhemi_count, r2_dhemi_scale и r2_dhemi_smooth.

**Distortion effects**
- 2004-04-28 ● [`no-1853`](../unofficial/no-1853.md): A distortion phase with combine elements is added to R2. / В R2 добавлена фаза дисторшна с элементами combine.
- 2004-05-08 ● [`build-1833`](../builds/build-1833.md): R1 gets a distortion pass and portal traversal uses scissor boxes. / R1 получает проход дисторшна, обход порталов использует scissor-боксы.

**R2 tone mapping**
- 2004-04-28 ● [`no-1853`](../unofficial/no-1853.md): Luminance targets 256-64-8-1 give tonemapping and bloom adaptation (r2_tonemap_middlegray). / Цели яркости 256-64-8-1 дают тонмаппинг и адаптацию bloom (r2_tonemap_middlegray).
- 2004-10-19 ▲ [`build-1936`](../builds/build-1936.md): R2 gets tone-mapping console variables and a fog-colour constant. / R2 получает консольные переменные тонмаппинга и константу цвета тумана.

**R2 translucent shadows**
- 2004-09-06 ● [`build-1893`](../builds/build-1893.md): Translucent shadows and a hardware depth shadow map arrive in R2. / В R2 появляются полупрозрачные тени и аппаратная карта теней глубины.

**Particle collisions**
- 2004-09-15 ● [`build-1902`](../builds/build-1902.md): Particles can collide with dynamic objects. / Частицы могут сталкиваться с динамическими объектами.

**Progressive meshes (VIPM)**
- 2004-09-30 ● [`build-1917`](../builds/build-1917.md): Tom Forsyth's sliding-window VIPM code goes into the editor tools and skeleton export builds progressive meshes. / Код скользящих окон VIPM Тома Форсайта попадает в инструменты редактора, экспорт скелетов строит прогрессивные меши.
- 2004-10-08 ● [`build-1925`](../builds/build-1925.md): Models get progressive levels of detail from a new OGF chunk built from VIPM swap records. / Модели получают прогрессивные уровни детализации из нового чанка OGF, построенного из записей VIPM.
- 2004-11-16 ▲ [`build-1964`](../builds/build-1964.md): Sliding-window progressive meshes are stored in OGF chunks and levels, and both renderers compute LOD from screen area. / Прогрессивные меши со скользящим окном хранятся в чанках OGF и уровнях, оба рендера считают LOD по площади на экране.

**R2 motion blur**
- 2004-12-16 ● [`build-1994`](../builds/build-1994.md): R2 gets motion blur. / R2 получает размытие движения.

**Render quality presets**
- 2005-01-28 ● [`build-2218`](../builds/build-2218.md): A 1600x900 video mode is added. / Добавлен видеорежим 1600x900.
- 2005-12-22 ● [`no-2365`](../unofficial/no-2365.md): The r___preset console variable loads rspec_*.ltx quality presets. / Консольная переменная r___preset загружает пресеты качества rspec_*.ltx.
- 2007-01-25 ● [`build-2945`](../builds/build-2945.md): rspec_minimum to rspec_extreme quality presets are added. / Добавлены пресеты качества от rspec_minimum до rspec_extreme.

**Particle system (old)**
- 2005-02-04 ✖ [`no-2194`](../unofficial/no-2194.md): The old particle systems are removed and trees are drawn as static visuals with detail support. / Старые системы частиц удалены, деревья рисуются как статические визуалы с поддержкой деталей.

**R2 cloud shadows**
- 2005-04-15 ● [`build-2205`](../builds/build-2205.md): Moving cloud shadows appear on the sun. / Появляются движущиеся тени облаков на солнце.

**Video playback (Theora)**
- 2005-07-27 ● [`build-2217`](../builds/build-2217.md): xrTheora_Stream plays .ogm video as textures. / xrTheora_Stream проигрывает видео .ogm как текстуры.
- 2005-10-25 ● [`build-2307`](../builds/build-2307.md): CUIVideoPlayerWnd plays Theora video while the actor sleeps. / CUIVideoPlayerWnd проигрывает видео Theora во время сна актёра.

**xrParticles (old)**
- 2006-03-16 ✖ [`build-2571`](../builds/build-2571.md): The old xrParticles_old library is deleted. / Старая библиотека xrParticles_old удалена.

## engine

```
                                   02  03  04  05  06  07  
Camera system                      ●───────●───────────●   
Skeletal animation                 ●──────◆●               
Collision (xrCDB)                   ◆──◆──◆─◆              
Save/load system                      ●──●────●────────●   
Scheduler                             ●─────────◆          
Level loading and precache            ●───●◆───●           
xrCore library                         ●──●◆─●─────────●   
Flashlight and night vision             ●────●             
Spatial database                        ●◆                 
Food and satiety                         ●─●─────────●     
Memory management                        ●─────────●───●   
Config system (ltx)                       ◆─◆─◆──●─◆       
Searchlights                               ●               
String handling                            ●               
Attachable items                           ●               
SecuROM copy protection                     ●              
Server entity factory                       ●▲             
Autosave                                      ●──────◆     
Screenshots                                   ●──────●     
Crash handling                                ◆────────●   
Switch objects                                ●            
Wounds and healing                                   ●─●   
Release: retail 1.0000                                 ●   
Patch 1.0001                                           ●   
```

**Camera system**
- 2002-02-03 ● [`build-1098`](../builds/build-1098.md): CDemoPlay and CDemoRecord play and record camera paths via splines and LightWave-style .anm motions. / Появляются CDemoPlay и CDemoRecord: запись и воспроизведение пролётов камеры по сплайнам и анимациям .anm.
- 2004-02-19 ● [`build-1844`](../builds/build-1844.md): Bloodsucker and explosion camera shakes are added. / Добавлены тряска камеры от кровососа и от взрывов.
- 2007-01-25 ● [`build-2945`](../builds/build-2945.md): CCameraLook2 look-at camera behind -psp with Shift auto-aim. / Камера CCameraLook2 от третьего лица за ключом -psp с автонаведением по Shift.

**Skeletal animation**
- 2002-02-03 ● [`build-1098`](../builds/build-1098.md): LightWave-style envelope and motion code (COMotion, CSMotion) enters the game and CObjectAnimator is rewritten on it. / В игру приходит код огибающих и движений в стиле LightWave (COMotion, CSMotion), на нём переписан CObjectAnimator.
- 2003-11-27 ◆ [`build-1610`](../builds/build-1610.md): SkeletonAnimated/Rigid/Custom replace old body-instance code and OGF_MOTIONS2 gets quantized keys. / SkeletonAnimated/Rigid/Custom заменяют старый код body-instance, формат OGF_MOTIONS2 получает квантованные ключи.
- 2004-02-19 ● [`build-1844`](../builds/build-1844.md): Skinning gets a hand-written SSE path in inline assembler. / Скиннинг получает рукописный SSE-путь на встроенном ассемблере.
- 2004-02-24 ▲ [`build-1849`](../builds/build-1849.md): Two-weight skinning gets a faster SSE path and a new 3DNow! path. / Скиннинг с двумя весами получает более быстрый SSE-путь и новый путь 3DNow!.

**Collision (xrCDB)**
- 2002-06-03 ◆ [`build-1154`](../builds/build-1154.md): RAPID OBB-trees are replaced by the new xrCDB.dll built on OPCODE AABB trees; engine, game and tools are ported. / Деревья RAPID OBB заменены новой xrCDB.dll на основе AABB-деревьев OPCODE; движок, игра и инструменты переведены на неё.
- 2003-03-24 ◆ [`build-1469`](../builds/build-1469.md): The OPCODE collision database becomes a stand-alone module. / База коллизий OPCODE становится отдельным модулем.
- 2003-12-03 ◆ [`build-1616`](../builds/build-1616.md): CDB::TRI stores u32 vertex indices instead of pointers. / CDB::TRI хранит индексы вершин u32 вместо указателей.
- 2004-06-17 ◆ [`build-1842`](../builds/build-1842.md): Simplification of the collision form is turned off again later. / Упрощение формы коллизий позднее снова отключено.

**Save/load system**
- 2002-11-12 ● [`build-1230`](../builds/build-1230.md): Save and load (F6/F9) work through the server, each entity writing its packets into the save file. / Сохранение и загрузка (F6/F9) работают через сервер: каждая сущность пишет свои пакеты в файл сохранения.
- 2003-07-15 ● [`build-1475`](../builds/build-1475.md): F7 / reload restarts the current level. / F7 / reload перезапускает текущий уровень.
- 2004-12-30 ● [`build-2008`](../builds/build-2008.md): Saves get screenshots, an autosave with an on-screen notice and new-game options for A-Life. / Сохранения получают скриншоты, автосохранение с экранным уведомлением и опции новой игры для A-Life.
- 2007-02-19 ◆ [`build-2939`](../builds/build-2939.md): Save and load dialogs are restyled with a delete button that removes .sav and .dds files. / Диалоги сохранения и загрузки перерисованы, кнопка удаления стирает файлы .sav и .dds.
- 2007-03-22 ● [`build-2947-patch1`](../builds/build-2947-patch1.md): A last save button and the load_last_save console command are added. / Добавлены кнопка последнего сохранения и консольная команда load_last_save.
- 2007-03-22 ◆ [`build-2947-patch1`](../builds/build-2947-patch1.md): current_server_entity_version goes from 5 to 6 and earlier saves stop working. / current_server_entity_version растёт с 5 до 6, сохранения прежних версий перестают работать.

**Scheduler**
- 2002-11-12 ● [`build-1230`](../builds/build-1230.md): A scheduler with Windows fibers and CPU-time budgets is added. / Добавлен планировщик на волокнах Windows с бюджетами процессорного времени.
- 2005-04-15 ◆ [`build-2205`](../builds/build-2205.md): CSheduler drops Win32 fibers for a time-sliced loop. / CSheduler отказывается от волокон Win32 в пользу цикла с квантами времени.

**Level loading and precache**
- 2002-11-15 ● [`build-1233`](../builds/build-1233.md): A precache pass renders frames while turning the camera before the level starts. / Проход предзагрузки рендерит кадры с поворотом камеры до старта уровня.
- 2003-12-16 ● [`build-1629`](../builds/build-1629.md): Textures load lazily on first use. / Текстуры загружаются лениво при первом использовании.
- 2004-02-03 ◆ [`build-1828`](../builds/build-1828.md): Textures are loaded by the renderer (IRender::texture_load), so R1 and R2 have their own loaders. / Текстуры загружаются рендером (IRender::texture_load), у R1 и R2 свои загрузчики.
- 2005-03-15 ● [`no-2205-mar`](../unofficial/no-2205-mar.md): Models are prefetched (models_Prefetch). / Модели предзагружаются (models_Prefetch).

**xrCore library**
- 2003-01-17 ● [`build-1465`](../builds/build-1465.md): The engine core is cut out into its own xrCore.dll. / Ядро движка выделено в отдельную библиотеку xrCore.dll.
- 2003-12-03 ● [`build-1616`](../builds/build-1616.md): Oles starts a 64-bit (AMD64) port of the core. / Олес начинает 64-битный порт ядра (AMD64).
- 2004-02-19 ◆ [`build-1844`](../builds/build-1844.md): The -no_dp3, -novs, -multipass and -emu_fog command-line switches are removed. / Ключи командной строки -no_dp3, -novs, -multipass и -emu_fog удалены.
- 2004-08-09 ◆ [`build-1865`](../builds/build-1865.md): The file system moves from a short-lived xrFS module into xrCore. / Файловая система переезжает из недолговечного модуля xrFS в xrCore.
- 2004-09-24 ● [`build-1911`](../builds/build-1911.md): smart_cast uses static_cast where the types allow it and dynamic_cast elsewhere, with debug checks of the fallbacks. / smart_cast использует static_cast, где позволяют типы, и dynamic_cast в остальных случаях, с отладочной проверкой.
- 2007-01-25 ● [`build-2945`](../builds/build-2945.md): The $app_data_root$ alias is added for configs, logs and server files. / Появляется алиас $app_data_root$ для конфигов, логов и файлов сервера.

**Flashlight and night vision**
- 2003-05-12 ● [`build-1472`](../builds/build-1472.md): A switchable flashlight (CTorch) appears. / Появляется включаемый фонарик (CTorch).
- 2004-09-24 ● [`build-1911`](../builds/build-1911.md): Night vision gets a key, a post-process effect, sounds and a battery. / Ночное видение получает клавишу, постпроцесс-эффект, звуки и батарею.

**Spatial database**
- 2003-06-05 ● [`build-1475`](../builds/build-1475.md): ISpatial_DB octree for renderable, collidable and light objects appears; the old ellipsoid sliding collision is removed. / Появляется октодерево ISpatial_DB для рендерируемых, коллизионных и световых объектов; старая скользящая коллизия эллипсоидов удалена.
- 2003-07-01 ◆ [`no-1468-jul`](../unofficial/no-1468-jul.md): Lights and renderables become spatial objects in both renderers, no longer depending on per-sector lists. / Источники света и рендерируемые объекты становятся пространственными объектами в обоих рендерерах, без списков по секторам.

**Food and satiety**
- 2003-08-19 ● [`build-1510`](../builds/build-1510.md): Survival parameters appear: satiety, radiation, bleeding, sleep, medkits and antirad. / Появляются параметры выживания: сытость, радиация, кровотечение, сон, аптечки и антирад.
- 2004-02-03 ● [`build-1828`](../builds/build-1828.md): Food items and breakable bottles (CFoodItem, CBottleItem) are added. / Добавлены еда и разбиваемые бутылки (CFoodItem, CBottleItem).
- 2006-08-02 ● [`build-2588`](../builds/build-2588.md): The actor gets satiety (UpdateSatiety). / Актёр получает сытость (UpdateSatiety).

**Memory management**
- 2003-08-21 ● [`build-1512`](../builds/build-1512.md): A -mem_debug mode fills allocated and freed blocks with 0xCC patterns. / Режим -mem_debug заполняет выделенные и освобождённые блоки шаблоном 0xCC.
- 2006-03-16 ● [`build-2571`](../builds/build-2571.md): Editors/MemoryStat viewer for memory dumps is written. / Написан просмотрщик памяти Editors/MemoryStat.
- 2007-01-25 ● [`build-2945`](../builds/build-2945.md): Doug Lea dlmalloc 2.8.3 is brought to the Lua VM and the renderers. / dlmalloc 2.8.3 подключён к Lua VM и рендерерам.

**Config system (ltx)**
- 2003-10-17 ◆ [`build-1569`](../builds/build-1569.md): monsters.ltx and weapons.ltx are split out of System.ltx. / monsters.ltx и weapons.ltx выделены из System.ltx.
- 2004-05-08 ◆ [`build-1833`](../builds/build-1833.md): weapons.ltx is split into one file per weapon. / weapons.ltx разбит на файлы по оружию.
- 2004-10-08 ◆ [`build-1925`](../builds/build-1925.md): New weapon files split out the SPAS-12, Colt and Fort pistols. / Новые файлы оружия выделяют SPAS-12 и пистолеты Colt и Fort.
- 2004-10-18 ◆ [`build-1935`](../builds/build-1935.md): Monster configs move to per-monster files with per-bone damage tables and a separate wound block. / Конфиги монстров переходят в файлы по монстрам с таблицами урона по костям и отдельным блоком ран.
- 2004-11-23 ◆ [`build-1971`](../builds/build-1971.md): The flat xrStalker folder becomes xrStalkerOld and a new xrStalker/Config tree is included from one System.ltx. / Плоская папка xrStalker становится xrStalkerOld, новое дерево xrStalker/Config подключается из единого System.ltx.
- 2005-07-27 ● [`build-2217`](../builds/build-2217.md): Ltx sections can inherit from one or more parents ([section]:a,b). / Секции ltx могут наследоваться от одного или нескольких родителей ([section]:a,b).
- 2006-03-16 ◆ [`build-2571`](../builds/build-2571.md): Dimitry splits the M_*.ltx configs into Physics, Movement, Attack, Sounds and Vision sections. / Dimitry делит конфиги M_*.ltx на секции Physics, Movement, Attack, Sounds и Vision.

**Searchlights**
- 2004-02-03 ● [`build-1828`](../builds/build-1828.md): Searchlights (O_SEARCH) with Lua aiming appear. / Появляются прожекторы (O_SEARCH) с наведением из Lua.
- 2004-02-04 ▲ [`build-1829`](../builds/build-1829.md): Searchlights get a guide bone and a rotation bone chosen in the editor (SPAWN_VERSION 46). / Прожекторы получают направляющую и поворотную кости, выбираемые в редакторе (SPAWN_VERSION 46).
- 2004-02-10 ◆ [`build-1835`](../builds/build-1835.md): Searchlights are renamed projectors (CLSID_OBJECT_PROJECTOR), get a cone bone and Lua on/off control. / Прожекторы переименованы в проекторы (CLSID_OBJECT_PROJECTOR), получают кость конуса и включение/выключение из Lua.

**String handling**
- 2004-02-04 ◆ [`build-1829`](../builds/build-1829.md): xr_strcmp replaces strcmp across the engine, Lua and the XML parser. / xr_strcmp заменяет strcmp во всём движке, Lua и XML-парсере.
- 2004-02-09 ● [`build-1834`](../builds/build-1834.md): Shared strings carry a CRC and are looked up by it; the log stores shared strings. / Общие строки получают CRC и ищутся по нему; лог хранит общие строки.
- 2004-02-19 ▲ [`build-1844`](../builds/build-1844.md): Object names, sections and visuals become shared strings (ref_str) across the engine. / Имена объектов, секции и визуалы становятся общими строками (ref_str) по всему движку.

**Attachable items**
- 2004-02-19 ● [`build-1844`](../builds/build-1844.md): Attachable items follow a bone: walkie-talkie on the head, radio in the hand. / Прикрепляемые предметы следуют за костью: рация на голове, радио в руке.

**SecuROM copy protection**
- 2004-05-08 ● [`build-1833`](../builds/build-1833.md): A SecuROM copy-protection check appears, turned on for release builds. / Появляется проверка защиты SecuROM, включаемая в релизных сборках.
- 2004-05-09 ● [`build-1834-may`](../builds/build-1834-may.md): SecuROM copy protection is turned on in release builds. / Защита SecuROM включена в релизных сборках.

**Server entity factory**
- 2004-06-17 ● [`build-1842`](../builds/build-1842.md): A table-driven object factory registers classes by CLSID and script name. / Табличная фабрика объектов регистрирует классы по CLSID и имени скрипта.
- 2004-06-25 ● [`build-1850`](../builds/build-1850.md): The server entity classes move into a new xrSE_Factory DLL that xrAI links without the game. / Серверные сущности переезжают в новую DLL xrSE_Factory, которую xrAI подключает без игры.
- 2004-06-25 ● [`build-1850`](../builds/build-1850.md): Server entities are exported to Lua and the first Lua-defined entity classes appear. / Серверные сущности экспортируются в Lua, появляются первые классы сущностей на Lua.
- 2004-08-09 ▲ [`build-1865`](../builds/build-1865.md): Server entities can be written in Lua with saved state and editor properties, and game types are registered from Lua. / Серверные сущности можно писать на Lua с сохраняемым состоянием и свойствами редактора, типы игр регистрируются из Lua.
- 2004-08-09 ▲ [`build-1865`](../builds/build-1865.md): xrSE_Factory exports create_entity and destroy_entity and the Level Editor loads it with LoadLibrary. / xrSE_Factory экспортирует create_entity и destroy_entity, Level Editor загружает её через LoadLibrary.

**Autosave**
- 2004-11-16 ● [`build-1964`](../builds/build-1964.md): A-Life autosaves on a configurable interval and a pause command freezes the device timers. / A-Life автосохраняется с настраиваемым интервалом, команда pause замораживает таймеры устройства.
- 2006-08-21 ◆ [`build-2607`](../builds/build-2607.md): The autosave interval grows from 5 minutes to 1 hour 5 minutes. / Интервал автосохранения вырос с 5 минут до 1 часа 5 минут.

**Screenshots**
- 2004-11-16 ● [`build-1964`](../builds/build-1964.md): Screenshots get modes for JPEG, cube maps and save-game thumbnails. / Скриншоты получают режимы JPEG, кубических карт и миниатюр сохранений.
- 2006-08-18 ◆ [`build-2604`](../builds/build-2604.md): The screenshot key becomes a binding (kSCREENSHOT) instead of fixed F12. / Клавиша скриншота становится привязкой (kSCREENSHOT) вместо фиксированной F12.
- 2006-08-18 ● [`build-2604`](../builds/build-2604.md): Autosaves store a screenshot. / Автосохранения сохраняют скриншот.

**Crash handling**
- 2004-12-30 ◆ [`build-2008`](../builds/build-2008.md): XRAY_EXCEPTIONS and THROW macros let script and AI errors be logged and survived instead of stopping the game. / Макросы XRAY_EXCEPTIONS и THROW позволяют логировать ошибки скриптов и ИИ и переживать их, не останавливая игру.
- 2007-01-25 ● [`build-2945`](../builds/build-2945.md): xrDebug builds a Fatal Error report with Abort/Retry/Ignore, stack trace and minidump. / xrDebug строит отчёт «Fatal Error» с Abort/Retry/Ignore, стеком вызовов и минидампом.

**Switch objects**
- 2004-12-30 ● [`build-2008`](../builds/build-2008.md): Switch objects with two animated states appear. / Появляются объекты-переключатели с двумя анимированными состояниями.

**Wounds and healing**
- 2006-08-02 ● [`build-2588`](../builds/build-2588.md): Stalkers get a wounded state set and kill wounded enemies. / Сталкеры получают набор состояний «ранен» и добивают раненых врагов.
- 2006-08-04 ◆ [`build-2590`](../builds/build-2590.md): Wounds now heal by a fixed amount instead of in proportion to size. / Раны теперь заживают на фиксированную величину, а не пропорционально размеру.
- 2007-01-25 ● [`build-2945`](../builds/build-2945.md): Stalkers collect critical wounds per body part and finish off critically wounded enemies. / Сталкеры накапливают критические ранения по частям тела и добивают критически раненых врагов.
- 2007-01-25 ● [`build-2945`](../builds/build-2945.md): control_critical_wound is added for monsters, first the dog, later bloodsucker, boar, flesh and controller animations. / Для монстров добавлен control_critical_wound, сначала у собаки, позже анимации кровососа, кабана, плоти и контроллера.
- 2007-01-25 ● [`build-2945`](../builds/build-2945.md): Wounded stalkers get a low-pose test and per-contact friction of dying bodies. / Раненые сталкеры получают проверку низкой позы и трение при контактах умирающих тел.

**Release: retail 1.0000**
- 2007-02-27 ● [`build-2947`](../builds/build-2947.md): This is the last build of the collection and the retail version 1.0000. / Это последняя сборка коллекции и розничная версия 1.0000.

**Patch 1.0001**
- 2007-03-22 ● [`build-2947-patch1`](../builds/build-2947-patch1.md): The first retail patch 1.0001 is released as an installer with binary diffs for engine DLLs. / Выходит первый патч 1.0001 в виде установщика с бинарными диффами движковых DLL.

## AI/A-Life

```
                                   02  03  04  05  06  07  
Stalker: AI core                    ●▲─●▲─●◆──▲●▲●         
AI: level graph and navigation        ●───●─────●          
A-Life: offline simulation            ●──●──◆────────◆     
NPC: Idol                               ●                  
Surge (emission)                         ●─●──●            
AI: patrol paths                          ●───◆            
AI: cover and level.ai data                ◆               
Stalker: needs (eating, drinking)          ●──●            
AI: GOAP planner                           ●▲──────◆       
AI: squad agent manager                     ●              
Stalker: vision and memory                  ◆─────●────◆   
Logic schemes (xr_logic)                    ▲▲             
A-Life: smart terrains (gulag)               ●●──▲●◆◆──◆   
AI: space restrictors                        ●             
Stalker: combat and grenades                 ◆───────●     
A-Life: respawn                               ◆────●       
AI: old A* and FSM code                        ✖           
Stalker: danger manager                          ●         
```

**Stalker: AI core**
- 2002-05-19 ● [`build-1114`](../builds/build-1114.md): The AI soldier appears with a state machine and A* search over AI nodes. / Появляется AI-солдат с конечным автоматом и поиском A* по AI-узлам.
- 2002-06-01 ▲ [`build-1096`](../builds/build-1096.md): AI soldier learns crouching, reload, friendly-fire checks and new states (defend, hurt, retreat, jump). / AI-солдат учится приседать, перезаряжаться, учитывать огонь по своим и получает состояния защиты, ранения, отступления и прыжка.
- 2002-08-28 ▲ [`build-1154`](../builds/build-1154.md): AI soldier gets patrol paths, body states, aiming and miss model, a hearing model and radio chatter. / AI-солдат получает патрульные пути, позы, модель прицеливания и промахов, слух и радиопереговоры.
- 2003-02-26 ● [`build-1465`](../builds/build-1465.md): CAI_Stalker appears with body states, movement and look types. / Появляется CAI_Stalker с состояниями тела, типами движения и взгляда.
- 2003-05-09 ▲ [`build-1469`](../builds/build-1469.md): Stalker AI gets a large state machine with cover, pursuit, search and sound exploration. / ИИ сталкера получает большой конечный автомат: укрытия, преследование, поиск и исследование звуков.
- 2003-12-19 ● [`build-1632`](../builds/build-1632.md): Stalkers get a table of movement parameters (walk, run, danger, damaged). / Сталкеры получают таблицу параметров движения (ходьба, бег, опасность, ранен).
- 2004-01-26 ◆ [`build-1851`](../builds/build-1851.md): Stalkers are rebuilt on manager classes (memory, sound, material, damage, location, selectors) with a templated state manager. / Сталкеры перестроены на классы-менеджеры (память, звук, материал, урон, расположение, селекторы) с шаблонным менеджером состояний.
- 2004-02-04 ▲ [`build-1829`](../builds/build-1829.md): Stalker weapon actions from Lua go through the object handler state machine. / Оружейные действия сталкеров из Lua идут через автомат состояний object handler.
- 2004-02-19 ▲ [`build-1844`](../builds/build-1844.md): Stalkers get new states for checking anomalies and hidden enemies. / Сталкеры получают новые состояния проверки аномалий и скрытых врагов.
- 2004-12-16 ▲ [`build-1994`](../builds/build-1994.md): Stalkers see the actor by light level, panic, carry weapons on their backs and use torches at night. / Сталкеры видят актёра в зависимости от освещённости, паникуют, носят оружие за спиной и ночью используют фонари.
- 2005-01-28 ● [`build-2218`](../builds/build-2218.md): Stohe starts a Lua state manager built on the action planner. / Stohe начинает Lua-менеджер состояний на базе планировщика действий.
- 2005-04-15 ▲ [`build-2205`](../builds/build-2205.md): The state manager drives stalker body, weapon, mental and animation states. / Менеджер состояний управляет телом, оружием, ментальным состоянием и анимациями сталкера.
- 2005-07-27 ● [`build-2217`](../builds/build-2217.md): A debug HUD for stalkers appears, with Alt+click to take control of an NPC. / Появляется отладочный HUD сталкеров с захватом управления NPC по Alt+клик.

**AI: level graph and navigation**
- 2002-12-17 ● [`build-1265`](../builds/build-1265.md): An off-line level graph compiled by xrAI from AI and respawn points is saved as level.graph and used by CAI_Space. / Оффлайн-граф уровня, компилируемый xrAI по AI-точкам и точкам респауна, сохраняется как level.graph и используется CAI_Space.
- 2003-11-27 ◆ [`build-1610`](../builds/build-1610.md): A new CLevelGraph / CGameGraph and a generic graph engine with compact level.ai nodes replace the old graph. / Новые CLevelGraph / CGameGraph и общий движок графов с компактными узлами level.ai заменяют прежний граф.
- 2003-12-03 ◆ [`build-1616`](../builds/build-1616.md): The movement manager is split into enemy, game, level, patrol and physics parts with template path managers. / Менеджер движения разделён на части (враг, игра, уровень, патруль, физика), появляются шаблонные менеджеры путей.
- 2003-12-10 ● [`build-1623`](../builds/build-1623.md): Smooth detail paths made of tangent circles are used by biting monsters. / Гладкие детальные пути из касательных окружностей используются кусающими монстрами.
- 2005-04-15 ● [`build-2205`](../builds/build-2205.md): CLevelNavigationGraph builds convex sectors over the AI map and stores them in level_sectors.ai. / CLevelNavigationGraph строит выпуклые сектора над AI-картой и хранит их в level_sectors.ai.

**A-Life: offline simulation**
- 2002-12-25 ● [`build-1465`](../builds/build-1465.md): A-Life off-line simulation of NPCs, traders, groups, items and zones over the level graph starts, with game.sav. / Начинается оффлайн-симуляция A-Life: NPC, торговцы, группы, предметы и зоны на графе уровня, сохранение game.sav.
- 2003-07-15 ▲ [`build-1475`](../builds/build-1475.md): A-Life gets organisations, research discoveries, traders with artefact orders and artefact-spawning zones. / A-Life получает организации, исследования, торговцев с заказами на артефакты и аномальные зоны, порождающие артефакты.
- 2003-08-21 ● [`build-1512`](../builds/build-1512.md): A-Life combat appears: monster against monster and monster against anomaly. / В A-Life появляются бои: монстр против монстра и монстр против аномалии.
- 2004-05-09 ◆ [`build-1834-may`](../builds/build-1834-may.md): ALife updates only offline interactive objects. / ALife обновляет только офлайн-интерактивные объекты.
- 2006-08-18 ◆ [`build-2604`](../builds/build-2604.md): The A-Life start time moves from 16:30 to 05:30. / Время старта A-Life сдвигается с 16:30 на 05:30.

**NPC: Idol**
- 2003-05-09 ● [`build-1469`](../builds/build-1469.md): A non-combat idol NPC (CAI_Idol) appears. / Появляется небоевой NPC-«идол» (CAI_Idol).

**Surge (emission)**
- 2003-07-15 ● [`build-1475`](../builds/build-1475.md): Surges scheduled a game week apart appear in A-Life. / В A-Life появляются выбросы, назначаемые с интервалом в игровую неделю.
- 2004-02-03 ● [`build-1828`](../builds/build-1828.md): A new vibros (emission) weather is added. / Добавлена новая погода "вибросы" (выброс).
- 2004-10-18 ● [`build-1935`](../builds/build-1935.md): Surges come every 96 game hours and call an on_surge hook on entities. / Выбросы случаются каждые 96 игровых часов и вызывают хук on_surge у сущностей.

**AI: patrol paths**
- 2003-12-03 ● [`build-1616`](../builds/build-1616.md): CPatrolPathManager is used by the stalker and Lua scripts. / CPatrolPathManager используется сталкером и скриптами Lua.
- 2003-12-16 ● [`build-1629`](../builds/build-1629.md): Patrol path links get probabilities for weighted random next points. / Связи патрульных путей получают вероятности — следующая точка выбирается случайно с весами.
- 2004-10-08 ◆ [`build-1925`](../builds/build-1925.md): A leader and follower patrol scheme replaces the old patrol and gulags get bandit camps. / Схема патруля лидер-ведомый заменяет старый патруль, у гулагов появляются лагеря бандитов.

**AI: cover and level.ai data**
- 2004-01-26 ◆ [`build-1851`](../builds/build-1851.md): level.ai stores cover in 4 bits per direction (XRAI_CURRENT_VERSION 5). / level.ai хранит укрытия по 4 бита на направление (XRAI_CURRENT_VERSION 5).
- 2004-02-19 ◆ [`build-1844`](../builds/build-1844.md): The AI compiler renumbers level.ai nodes by position (XRAI_CURRENT_VERSION 6) and spawn merging runs per level in threads. / AI-компилятор перенумеровывает узлы level.ai по позиции (XRAI_CURRENT_VERSION 6), слияние спавна идёт по уровням в потоках.

**Stalker: needs (eating, drinking)**
- 2004-02-09 ● [`build-1834`](../builds/build-1834.md): Stalkers can eat and drink through the object handler with item_ animations. / Сталкеры могут есть и пить через object handler с анимациями item_.
- 2004-11-16 ● [`build-1964`](../builds/build-1964.md): Stalkers track needs for food, medkits and ammo. / Сталкеры отслеживают потребности в еде, аптечках и патронах.

**AI: GOAP planner**
- 2004-02-24 ● [`build-1849`](../builds/build-1849.md): Dima adds the first GOAP state manager headers. / Dima добавляет первые заголовки менеджера состояний GOAP.
- 2004-05-08 ▲ [`build-1833`](../builds/build-1833.md): Stalker AI moves to GOAP with A* and Dijkstra planning, motivations and cover search, and the planner is opened to Lua. / ИИ сталкеров переходит на GOAP с планированием A* и Дейкстры, мотивациями и поиском укрытий, планировщик открыт для Lua.
- 2006-03-16 ◆ [`build-2571`](../builds/build-2571.md): state_mgr_goap.script gives a GOAP-based state manager. / state_mgr_goap.script даёт менеджер состояний на основе GOAP.

**AI: squad agent manager**
- 2004-06-17 ● [`build-1842`](../builds/build-1842.md): An agent manager coordinates squads with GOAP, distributes enemies and gives orders. / Менеджер агентов координирует отряды через GOAP, распределяет врагов и отдаёт приказы.

**Stalker: vision and memory**
- 2004-06-17 ◆ [`build-1842`](../builds/build-1842.md): Stalker vision accumulates a visibility value over time and accounts for material transparency. / Зрение сталкеров накапливает видимость со временем и учитывает прозрачность материала.
- 2005-10-25 ● [`build-2307`](../builds/build-2307.md): CActorMemory gives the actor a visual memory, used by binoculars and to hide unseen enemy map spots. / CActorMemory даёт актёру зрительную память, используемую биноклем и для скрытия невидимых меток врагов на карте.
- 2007-02-27 ◆ [`build-2947`](../builds/build-2947.md): m_stalker.ltx gets longer vision settings and can_select_items off. / m_stalker.ltx получает новые настройки зрения и can_select_items = off.

**Logic schemes (xr_logic)**
- 2004-06-25 ▲ [`build-1850`](../builds/build-1850.md): New Lua schemes cover wounded stalkers, scouts, followers, patrols, campers with searchlights and novices. / Новые Lua-схемы: раненые сталкеры, разведчики, ведомые, патрули, кемперы с прожекторами и новички.
- 2004-08-09 ▲ [`build-1865`](../builds/build-1865.md): Schemes for state, robbers, report, talker, scientist, sniper, chaser, ambush, bandit and bodyguard are added. / Добавлены схемы: состояние, грабители, доклад, болтун, учёный, снайпер, преследователь, засада, бандит, телохранитель.

**A-Life: smart terrains (gulag)**
- 2004-08-09 ● [`build-1865`](../builds/build-1865.md): The gulag script hands out prioritised jobs (guard, patrol, sleeper, follower) to faction members. / Скрипт гулага раздаёт членам группировки приоритетные задания (охрана, патруль, спящий, ведомый).
- 2004-09-24 ▲ [`build-1911`](../builds/build-1911.md): gulag_tasks.script gives faction members jobs on their territory and move_mgr.script becomes a patrol state machine. / gulag_tasks.script даёт членам группировки задания на их территории, move_mgr.script становится автоматом патруля.
- 2004-09-30 ● [`build-1917`](../builds/build-1917.md): Gulags play loudspeaker music at the blockpost and guard jobs become walker jobs. / Гулаги играют музыку из громкоговорителя на блокпосту, охранные задания становятся заданиями ходьбы.
- 2004-10-18 ● [`build-1935`](../builds/build-1935.md): Smart terrains appear as a server entity with a Lua class that holds touching monsters offline for a while. / Смарт-террейны появляются как серверная сущность с Lua-классом, на время удерживающим касающихся монстров оффлайн.
- 2005-07-27 ▲ [`build-2217`](../builds/build-2217.md): The state manager adds campfire stories and attachable bread, vodka, guitar and harmonica. / Менеджер состояний получает рассказы у костра и предметы в руках: хлеб, водку, гитару и губную гармошку.
- 2005-10-25 ● [`build-2307`](../builds/build-2307.md): Storm adds the gulag_kishka scripts. / Storm добавляет скрипты gulag_kishka.
- 2006-03-16 ◆ [`build-2571`](../builds/build-2571.md): CALifeHumanBrain and CALifeMonsterBrain replace the old A-Life human handler and send NPCs and monsters to smart terrains. / CALifeHumanBrain и CALifeMonsterBrain заменяют старый обработчик A-Life и отправляют NPC и монстров в умные территории.
- 2006-03-16 ◆ [`build-2571`](../builds/build-2571.md): xr_gulag.script is rewritten around a gulag class bound to smart_terrain_binder, with ranks, presets and distance-based job filling. / xr_gulag.script переписан вокруг класса gulag, привязанного к smart_terrain_binder, с рангами, пресетами и распределением работ по расстоянию.
- 2006-05-04 ◆ [`build-2559`](../builds/build-2559.md): smart_terrain_presets.ltx replaces general_lager.ltx and general_lair.ltx with per-level rank and strength classes. / smart_terrain_presets.ltx заменяет general_lager.ltx и general_lair.ltx классами рангов и силы по уровням.
- 2007-02-19 ◆ [`build-2939`](../builds/build-2939.md): se_smart_terrain is reworked and script server classes O_PHYS_S, SPC_RS_S, C_HLCP_S and AI_TRD_S are added. / se_smart_terrain переработан, добавлены скриптовые серверные классы O_PHYS_S, SPC_RS_S, C_HLCP_S и AI_TRD_S.

**AI: space restrictors**
- 2004-09-06 ● [`build-1893`](../builds/build-1893.md): A space_restrictor game object lets designers keep NPCs inside or outside marked shapes (spawn version 73). / Объект space_restrictor позволяет держать NPC внутри или вне заданных форм (версия спавна 73).

**Stalker: combat and grenades**
- 2004-09-30 ◆ [`build-1917`](../builds/build-1917.md): About a thousand lines of old stalker combat actions are removed. / Удалено около тысячи строк старых боевых действий сталкеров.
- 2006-08-02 ● [`build-2588`](../builds/build-2588.md): Stalkers throw grenades on a minimum-velocity ballistic arc. / Сталкеры бросают гранаты по баллистической дуге минимальной скорости.

**A-Life: respawn**
- 2004-10-19 ◆ [`build-1936`](../builds/build-1936.md): Spawn groups get probability, spawn intervals, control section and flags such as on surge only and single time; spawn format goes from version 81 to 85. / Группы спавна получают вероятность, интервалы, контрольную секцию и флаги вроде "только при выбросе" и "один раз"; формат спавна переходит с версии 81 на 85.
- 2006-03-16 ● [`build-2571`](../builds/build-2571.md): se_respawn.script adds weighted spawn lists capped by sim_statistic.script, filling the Zone with sim_* stalkers and bandits. / se_respawn.script добавляет взвешенные списки спавна с лимитами из sim_statistic.script; Зона наполняется сталкерами и бандитами sim_*.

**AI: old A* and FSM code**
- 2005-01-22 ✖ [`build-2212`](../builds/build-2212.md): The old A* and FSM AI code is deleted from xrGame and stalkers react to grenades and avoid danger locations. / Старый код ИИ на A* и FSM удалён из xrGame, сталкеры реагируют на гранаты и избегают опасных мест.

**Stalker: danger manager**
- 2005-07-27 ● [`build-2217`](../builds/build-2217.md): Stalkers react to dangers (CDangerObject, best_danger in Lua, xr_danger.script). / Сталкеры реагируют на опасности (CDangerObject, best_danger в Lua, xr_danger.script).

## monsters

```
                                   02  03  04  05  06  07  
Monster: hen                        ●─✖                    
Monster: rat                        ●─▲────────────✖       
Monster: zombie                     ●─◆──────●             
Monster: crow                       ●                      
Monster: dog                          ●────▲               
Monster: flesh                           ●                 
Monster: chimera                         ●──▲              
Monster: red dog                         ●                 
Monster: bloodsucker                     ●───▲▲────◆       
Monster: boar                             ●                
Monster AI: movement and jumping          ●─────●◆●─────◆  
Monster: pseudodog                        ●─▲              
Monster AI: squads and morale             ●─◆●●────●─▲     
Monster: biting attack                     ◆               
Monster: burer                              ●────▲         
Monster: controller                         ●▲──▲──◆       
Monster: giant                              ●              
Monster: poltergeist                         ▲─────◆─◆     
Monster: corpses and body parts              ●─────●───●   
Monster: fracture                            ●             
Monster: snork                                ●            
Monster: cat                                  ●            
Monster: tushkano                              ●           
Monster: phantoms                               ●          
Monster: psy dog                                  ●        
```

**Monster: hen**
- 2002-04-05 ● [`build-1114`](../builds/build-1114.md): The hen (CAI_Hen) appears as one of Dima's first monsters. / Появляется курица (CAI_Hen) — один из первых монстров Димы.
- 2002-11-12 ✖ [`build-1230`](../builds/build-1230.md): The hen is removed. / Курица удалена.

**Monster: rat**
- 2002-05-19 ● [`build-1114`](../builds/build-1114.md): The rat appears with a state machine, selectors and A* search over AI nodes. / Появляется крыса с конечным автоматом, селекторами и поиском A* по AI-узлам.
- 2002-11-12 ▲ [`build-1230`](../builds/build-1230.md): Rats get data-driven evaluation functions, morale, hearing and retreat. / Крысы получают управляемые данными функции оценки, мораль, слух и отступление.
- 2002-11-15 ▲ [`build-1233`](../builds/build-1233.md): Rat groups switch between active and passive scheduling by the share of active members. / Группы крыс переключаются между активным и пассивным расписанием по доле активных.
- 2002-12-06 ▲ [`build-1254`](../builds/build-1254.md): Rats get pursuit, recoil, return-home and corpse eating states. / Крысы получают состояния преследования, отдачи, возврата домой и поедания трупов.
- 2006-03-16 ✖ [`build-2571`](../builds/build-2571.md): The old rat AI is removed. / Старый ИИ крыс удалён.

**Monster: zombie**
- 2002-05-19 ● [`build-1114`](../builds/build-1114.md): The zombie appears as an AI monster. / Появляется зомби как AI-монстр.
- 2002-12-06 ◆ [`build-1254`](../builds/build-1254.md): The zombie is rebuilt from the rat code with resurrection and its own sounds. / Зомби переписан на основе кода крысы: воскрешение и собственный набор звуков.
- 2004-08-09 ● [`build-1865`](../builds/build-1865.md): The zombie becomes a monster class with its own attacks. / Зомби становится классом монстра со своими атаками.
- 2004-09-15 ▲ [`build-1902`](../builds/build-1902.md): The zombie fakes death. / Зомби притворяется мёртвым.

**Monster: crow**
- 2002-05-19 ● [`build-1114`](../builds/build-1114.md): The crow appears as an AI creature. / Появляется ворона как AI-существо.

**Monster: dog**
- 2002-12-17 ● [`build-1265`](../builds/build-1265.md): A first dog AI (CAI_Dog) appears. / Появляется первый ИИ собаки (CAI_Dog).
- 2004-02-03 ▲ [`build-1828`](../builds/build-1828.md): Dog, pseudodog, flesh and boar are rebalanced many times. / Собака, псевдособака, плоть и кабан много раз перебалансируются.

**Monster: flesh**
- 2003-07-15 ● [`build-1475`](../builds/build-1475.md): The first mutant, the flesh (CAI_Biting family), appears with its own animation, memory and state machine. / Появляется первый мутант — плоть (семейство CAI_Biting) со своей анимацией, памятью и автоматом состояний.
- 2003-08-19 ▲ [`build-1510`](../builds/build-1510.md): The flesh gets its own class CAI_Flesh. / Плоть получает собственный класс CAI_Flesh.

**Monster: chimera**
- 2003-07-15 ● [`build-1475`](../builds/build-1475.md): The chimera entity appears. / Появляется сущность химеры.
- 2004-05-08 ▲ [`build-1833`](../builds/build-1833.md): Telekinesis is added for the chimera and burer. / Телекинез добавлен для химеры и бюрера.

**Monster: red dog**
- 2003-08-19 ● [`build-1510`](../builds/build-1510.md): A red dog appears. / Появляется рыжая собака.

**Monster: bloodsucker**
- 2003-09-15 ● [`build-1537`](../builds/build-1537.md): Bloodsucker bone manipulation and corpse eating appear. / Появляются манипуляции костями кровососа и поедание трупов.
- 2004-09-06 ▲ [`build-1893`](../builds/build-1893.md): The bloodsucker gets energy-driven invisibility. / Кровосос получает невидимость на основе энергии.
- 2004-12-16 ▲ [`build-1994`](../builds/build-1994.md): The bloodsucker gets a vampire attack that takes control of the actor. / Кровосос получает вампирскую атаку, берущую под контроль актёра.
- 2006-03-16 ◆ [`build-2571`](../builds/build-2571.md): The bloodsucker is reworked with vampire attack, predator mode and invisibility. / Кровосос переработан: атака-вампиризм, режим хищника и невидимость.

**Monster: boar**
- 2003-10-06 ● [`build-1558`](../builds/build-1558.md): The boar (CAI_Boar) arrives. / Появляется кабан (CAI_Boar).

**Monster AI: movement and jumping**
- 2003-10-06 ● [`build-1558`](../builds/build-1558.md): Monsters get a motion manager with day/night rest logic and invisibility modules. / Монстры получают менеджер движений, логику отдыха день/ночь и модули невидимости.
- 2005-04-25 ● [`build-2215`](../builds/build-2215.md): Monsters can jump over physics objects, first the chimera. / Монстры могут перепрыгивать физические объекты, сначала химера.
- 2005-07-27 ◆ [`build-2217`](../builds/build-2217.md): Monster jumps move into CControlJump and CControlManagerCustom, adding rotation jumps and the bloodsucker run attack. / Прыжки монстров переносятся в CControlJump и CControlManagerCustom; добавлены прыжки с поворотом и атака кровососа с бега.
- 2005-10-25 ● [`build-2307`](../builds/build-2307.md): CMonsterCoverManager adds squad cover locking and attack-camp states. / CMonsterCoverManager добавляет блокировку укрытий отрядом и состояния засады.
- 2007-06-28 ◆ [`build-2947-tail`](../builds/build-2947-tail.md): Monster going_speed falls from 5.0 to 2.0 and respawn delays grow to an hour. / going_speed монстров падает с 5.0 до 2.0, задержки респавна растут до часа.

**Monster: pseudodog**
- 2003-11-27 ● [`build-1610`](../builds/build-1610.md): The pseudodog appears, with monster groups and a damaged state. / Появляется псевдособака, а также группы монстров и состояние «ранен».
- 2004-05-08 ▲ [`build-1833`](../builds/build-1833.md): The pseudodog gets a psi attack. / Псевдособака получает пси-атаку.

**Monster AI: squads and morale**
- 2003-12-03 ● [`build-1616`](../builds/build-1616.md): A squad-task state for monsters appears. / Появляется состояние отрядной задачи для монстров.
- 2004-05-09 ◆ [`build-1834-may`](../builds/build-1834-may.md): The squad attack algorithm of biting monsters is dropped. / Алгоритм групповой атаки кусающих монстров убран.
- 2004-09-06 ● [`build-1893`](../builds/build-1893.md): A squad system lets biting monsters attack and rest together. / Система отрядов позволяет кусающим монстрам атаковать и отдыхать вместе.
- 2004-09-15 ▲ [`build-1902`](../builds/build-1902.md): Monster squads coordinate attacks and every monster gets its own attack camera effect. / Отряды монстров координируют атаки, каждый монстр получает свой эффект камеры при атаке.
- 2004-12-16 ● [`build-1994`](../builds/build-1994.md): Monsters get morale, species-based relations and run attacks. / Монстры получают мораль, отношения по видам и атаки на бегу.
- 2006-03-16 ● [`build-2571`](../builds/build-2571.md): Monsters get weak/normal/strong ranks with spec_rank and community. / Монстры получают ранги слабый/обычный/сильный с spec_rank и community.
- 2006-08-02 ▲ [`build-2588`](../builds/build-2588.md): Monster squads extend to a team/squad/group table with locked corpses. / Отряды монстров расширены до таблицы команда/отряд/группа с блокировкой трупов.

**Monster: biting attack**
- 2004-01-26 ▲ [`build-1851`](../builds/build-1851.md): Biting monsters get velocity masks, squad attack algorithms, step sounds and corpse approach; monsters.ltx is split per monster. / Кусающие монстры получают маски скоростей, алгоритмы групповой атаки, звуки шагов и подход к трупу; monsters.ltx разбит на файлы по монстрам.
- 2004-02-09 ◆ [`build-1834`](../builds/build-1834.md): Biting monsters are rebuilt on the new CMonsterMovement class with shared monster data. / Кусающие монстры перестроены на новый класс CMonsterMovement с общими данными.

**Monster: burer**
- 2004-05-08 ● [`build-1833`](../builds/build-1833.md): The burer class appears with gravi and tele attacks. / Появляется бюрер с гравитационной и телекинетической атаками.
- 2005-08-11 ▲ [`build-2232`](../builds/build-2232.md): The burer gets gravi and tele strike blocks and an indoor telekinesis attack. / Бюрер получает блоки гравитационной и телеатаки и телекинез в помещениях.

**Monster: controller**
- 2004-05-08 ● [`build-1833`](../builds/build-1833.md): The controller class appears. / Появляется контролёр.
- 2004-06-25 ▲ [`build-1850`](../builds/build-1850.md): The controller gets control of up to four monsters with new attack and control states. / Контролёр управляет до четырёх монстров, появляются новые состояния атаки и контроля.
- 2004-08-09 ▲ [`build-1865`](../builds/build-1865.md): The controller gets a psy aura with telepathic hits. / Контролёр получает пси-ауру с телепатическими ударами.
- 2005-04-15 ▲ [`build-2205`](../builds/build-2205.md): The controller can take over other monsters. / Контролёр может брать под контроль других монстров.
- 2006-03-16 ◆ [`build-2571`](../builds/build-2571.md): The controller gets a reworked psy hit and tube attack. / Контроллер получает переработанный пси-удар и атаку «трубой».

**Monster: giant**
- 2004-05-08 ● [`build-1833`](../builds/build-1833.md): The pseudo-giant class appears with earthquake steps. / Появляется псевдогигант с землетрясением при шагах.
- 2004-05-09 ▲ [`build-1834-may`](../builds/build-1834-may.md): The giant gets its own attack and idle sounds. / Гигант получает собственные звуки атаки и покоя.

**Monster: poltergeist**
- 2004-08-09 ▲ [`build-1865`](../builds/build-1865.md): The poltergeist gets energy-driven invisibility, fireballs and telekinesis. / Полтергейст получает невидимость на основе энергии, огненные шары и телекинез.
- 2006-03-16 ◆ [`build-2571`](../builds/build-2571.md): The poltergeist flame attack is reworked. / Переработана огненная атака полтергейста.
- 2006-08-02 ◆ [`build-2588`](../builds/build-2588.md): The poltergeist is split into telekinesis and flame abilities. / Полтергейст разделён на способности телекинеза и огня.

**Monster: corpses and body parts**
- 2004-08-09 ● [`build-1865`](../builds/build-1865.md): Destroyed corpses are swapped for crash models. / Уничтоженные трупы заменяются моделями разрушения.
- 2006-03-16 ● [`build-2571`](../builds/build-2571.md): Mutants drop body parts from monster_items.ltx. / Мутанты оставляют части тела по monster_items.ltx.
- 2007-02-19 ● [`build-2939`](../builds/build-2939.md): Monsters get separate *_dead corpse models in 36 files. / Монстры получают отдельные модели трупов *_dead в 36 файлах.

**Monster: fracture**
- 2004-09-06 ● [`build-1893`](../builds/build-1893.md): The fracture monster arrives. / Появляется монстр "излом".
- 2004-09-15 ▲ [`build-1902`](../builds/build-1902.md): The fracture monster gets a state manager. / Монстр "излом" получает менеджер состояний.

**Monster: snork**
- 2004-10-08 ● [`build-1925`](../builds/build-1925.md): The snork monster arrives. / Появляется монстр снорк.
- 2004-10-18 ▲ [`build-1935`](../builds/build-1935.md): The snork gets animations and jumping. / Снорк получает анимации и прыжки.

**Monster: cat**
- 2004-11-16 ● [`build-1964`](../builds/build-1964.md): The cat monster arrives with jumps and jump attacks. / Появляется монстр кошка с прыжками и атаками в прыжке.

**Monster: tushkano**
- 2005-01-28 ● [`build-2218`](../builds/build-2218.md): The tushkano monster appears with its own community. / Появляется монстр тушкано со своим сообществом.

**Monster: phantoms**
- 2005-04-15 ● [`build-2205`](../builds/build-2205.md): The psy-antenna spawns phantoms. / Пси-антенна порождает фантомов.

**Monster: psy dog**
- 2005-10-25 ● [`build-2307`](../builds/build-2307.md): The psy dog with phantoms and a psy aura is added. / Добавляется псевдопсина (психо-пёс) с фантомами и пси-аурой.

## weapons

```
                                   02  03  04  05  06  07  
Weapon: Groza                      ●                       
Weapon: shotguns                   ●──●─────●──▲─────●     
Bullets and ballistics             ●───────◆●────────●     
Weapon: scopes and zoom            ●──────●─────●──●       
Weapon: AK-74 / LR-300              ●─────────────▲        
Weapon: FN2000                      ◆                      
Weapon: pistols                     ◆●─────●               
Weapon: SVD                            ●────◆              
Weapon: RPG-7                           ●──◆●              
Grenades                                ●                  
Weapon: VAL, Vintorez, Walther, US      ●                  
Weapon: grenade launchers                ●─────●─────●     
Outfits and armour                       ●────●──●▲─────▲  
Weapon: addons and silencers              ●▲──▲            
Weapon: recoil and shooting                ◆─▲───────●     
Weapon: mounted gun                         ●              
Weapon balance                              ◆──────────◆   
Dropped item lifetime                       ◆              
Weapon: L85                                 ●              
Weapon: gauss rifle                         ●              
Weapon: knife                                 ◆─●────◆     
Binoculars                                      ●          
Weapon: G36                                      ●         
Flare device                                            ●  
```

**Weapon: Groza**
- 2002-02-02 ● [`build-1097`](../builds/build-1097.md): CWeaponGroza (derived from the EMS rifle) appears. / Появляется оружие CWeaponGroza (на основе винтовки EMS).

**Weapon: shotguns**
- 2002-02-02 ● [`build-1097`](../builds/build-1097.md): CWeaponProtecta appears together with weapon hide/show switching on keys 1-9. / Появляется CWeaponProtecta, а также переключение оружия клавишами 1–9 со спрятыванием и показом.
- 2002-12-06 ● [`build-1254`](../builds/build-1254.md): CWeaponShotgun, named TOZ34 at the end of the segment, appears with automatic reload. / Появляется CWeaponShotgun, к концу сегмента названный ТОЗ-34, с автоматической перезарядкой.
- 2004-06-17 ● [`build-1842`](../builds/build-1842.md): The BM-16 shotgun is added. / Добавлено ружьё БМ-16.
- 2005-01-22 ▲ [`build-2212`](../builds/build-2212.md): The BM-16 shotgun arrives, and shotguns load shell by shell. / Появляется ружьё БМ-16, дробовики заряжаются патрон за патроном.
- 2006-08-02 ● [`build-2588`](../builds/build-2588.md): Shotguns get their own server entity CSE_ALifeItemWeaponShotGun. / Дробовики получают собственную серверную сущность CSE_ALifeItemWeaponShotGun.

**Bullets and ballistics**
- 2002-02-02 ● [`build-1097`](../builds/build-1097.md): Bullet tracers (CTracer) and weapon camera effectors for recoil, kick and bobbing appear. / Появляются трассеры пуль (CTracer) и камерные эффекты оружия: отдача, толчок выстрела, покачивание.
- 2004-02-19 ◆ [`build-1844`](../builds/build-1844.md): Bolts become server entities (SPAWN_VERSION 51). / Болты становятся серверными сущностями (SPAWN_VERSION 51).
- 2004-05-08 ● [`build-1833`](../builds/build-1833.md): A bullet manager with ballistics and tracers is added. / Добавлен менеджер пуль с баллистикой и трассерами.
- 2006-08-02 ● [`build-2588`](../builds/build-2588.md): Bullet tracers (tracers, tracer_color_ID) are added. / Добавляются трассеры пуль (tracers, tracer_color_ID).

**Weapon: scopes and zoom**
- 2002-02-02 ● [`build-1097`](../builds/build-1097.md): Optical zoom with a dynamic field of view is added. / Добавлен оптический зум с динамическим полем зрения.
- 2003-12-03 ● [`build-1616`](../builds/build-1616.md): Scopes get zoom (scope_zoom_factor) and an overlay texture. / Прицелы получают зум (scope_zoom_factor) и оверлейную текстуру.
- 2005-04-25 ● [`build-2215`](../builds/build-2215.md): The mouse wheel changes scope zoom in three steps. / Колесо мыши меняет зум прицела в три шага.
- 2006-03-16 ● [`build-2571`](../builds/build-2571.md): Weapons get iron sights, sprint idles and ballistic grenade-launcher aiming. / Оружие получает механические прицелы, анимации бега и баллистическое наведение подствольника.

**Weapon: AK-74 / LR-300**
- 2002-05-19 ● [`build-1114`](../builds/build-1114.md): CWeaponMagazined and CWeaponAutoRifle base classes arrive with ammo, reload, new AK-74, LR-300 and HPSA. / Появляются базовые классы CWeaponMagazined и CWeaponAutoRifle с патронами и перезарядкой, новые AK-74, LR-300 и HPSA.
- 2005-10-25 ▲ [`build-2307`](../builds/build-2307.md): The LR300 gets an M203 grenade launcher and the FN2000 is built up. / LR300 получает подствольный гранатомёт M203, дорабатывается FN2000.

**Weapon: FN2000**
- 2002-05-19 ◆ [`build-1114`](../builds/build-1114.md): Groza is renamed FN2000. / Groza переименована в FN2000.

**Weapon: pistols**
- 2002-06-01 ◆ [`build-1096`](../builds/build-1096.md): The HPSA pistol class is removed again. / Класс пистолета HPSA снова удалён.
- 2002-08-28 ● [`build-1154`](../builds/build-1154.md): Pistols (PM, FORT) and binoculars with zoom appear. / Появляются пистолеты (ПМ, FORT) и бинокль с зумом.
- 2004-01-26 ● [`build-1851`](../builds/build-1851.md): A PB pistol is added. / Добавлен пистолет ПБ.

**Weapon: SVD**
- 2003-03-05 ● [`build-1465`](../builds/build-1465.md): Weapons SVD and SVU appear. / Появляются винтовки SVD и SVU.
- 2004-05-09 ◆ [`build-1834-may`](../builds/build-1834-may.md): The SVD no longer misfires. / СВД больше не даёт осечек.

**Weapon: RPG-7**
- 2003-05-09 ● [`build-1469`](../builds/build-1469.md): RPG-7 with a physical rocket and smoke trail appears. / Появляется РПГ-7 с физической ракетой и дымовым следом.
- 2004-02-03 ◆ [`build-1828`](../builds/build-1828.md): An RPG-7 grenade is split out. / Граната РПГ-7 выделена отдельно.
- 2004-05-08 ● [`build-1833`](../builds/build-1833.md): The RPG rocket appears. / Появляется ракета РПГ.

**Grenades**
- 2003-05-09 ● [`build-1469`](../builds/build-1469.md): F1 and RGD-5 grenades with explosions and dynamic light appear. / Появляются гранаты Ф-1 и РГД-5 со взрывами и динамическим светом.

**Weapon: VAL, Vintorez, Walther, USP45**
- 2003-05-09 ● [`build-1469`](../builds/build-1469.md): VAL, Vintorez, Walther and USP45 appear along with weapon wear. / Появляются ВАЛ, Винторез, Walther и USP45, а также износ оружия.

**Weapon: grenade launchers**
- 2003-07-15 ● [`build-1475`](../builds/build-1475.md): Knife and grenade launcher on assault rifles appear. / Появляются нож и подствольный гранатомёт на штурмовых винтовках.
- 2005-01-22 ● [`build-2212`](../builds/build-2212.md): The six-round RG-6 grenade launcher arrives. / Появляется шестизарядный гранатомёт РГ-6.
- 2006-08-18 ● [`build-2604`](../builds/build-2604.md): CSE_ALifeItemWeaponMagazinedWGL adds the grenade mode and is exported to Lua. / CSE_ALifeItemWeaponMagazinedWGL добавляет режим подствольника и экспортируется в Lua.

**Outfits and armour**
- 2003-09-15 ● [`build-1537`](../builds/build-1537.md): Four suits (scientific, stalker, military, exoskeleton) with immunities and edible items appear. / Появляются четыре костюма (научный, сталкерский, военный, экзоскелет) с иммунитетами и съедобные предметы.
- 2004-10-08 ◆ [`build-1925`](../builds/build-1925.md): Hit immunities move into their own class and shared immunities_sect/condition_sect sections, with tuned wounds and bleeding. / Иммунитеты к ударам вынесены в отдельный класс и общие секции immunities_sect/condition_sect, раны и кровотечение перенастроены.
- 2004-10-19 ● [`build-1936`](../builds/build-1936.md): New outfits are added for bandits, the army and Freedom. / Добавлены новые костюмы для бандитов, армии и Свободы.
- 2005-08-11 ● [`build-2232`](../builds/build-2232.md): Outfits get per-bone armour in outfit.ltx. / Костюмы получают броню по костям в outfit.ltx.
- 2005-10-25 ▲ [`build-2307`](../builds/build-2307.md): Stalkers get per-bone armour (SBoneProtections) with directional hit markers. / Сталкеры получают броню по костям (SBoneProtections) с направленными маркерами попаданий.
- 2007-06-28 ▲ [`build-2947-tail`](../builds/build-2947-tail.md): [identity_immunities] gets hit probabilities per difficulty, 0.20-0.50. / [identity_immunities] получает вероятности попадания по сложностям 0.20–0.50.

**Weapon: addons and silencers**
- 2003-11-27 ● [`build-1610`](../builds/build-1610.md): Weapon addons (scope, silencer, grenade launcher) that can be disabled, permanent or attachable appear, synced over network. / Появляются навесные модули оружия (прицел, глушитель, подствольник): отключаемые, постоянные или съёмные, с сетевой синхронизацией.
- 2004-02-09 ▲ [`build-1834`](../builds/build-1834.md): Silencers get their own hit power, impulse, fire distance and shot sound; the spawn data stores ammo type (SPAWN_VERSION 47). / Глушители получают свою силу удара, импульс, дальность и звук выстрела; спавн хранит тип патронов (SPAWN_VERSION 47).
- 2004-12-16 ▲ [`build-1994`](../builds/build-1994.md): Weapons get attachable silencers and HUD inertia. / Оружие получает съёмные глушители и инерцию HUD.

**Weapon: recoil and shooting**
- 2004-01-26 ◆ [`build-1851`](../builds/build-1851.md): Firing code moves into CShootingObject shared with explosives; weapons get shell ejection, smoke and a second fire point. / Код стрельбы переносится в CShootingObject, общий с взрывчаткой; оружие получает вылет гильз, дым и вторую точку выстрела.
- 2004-09-24 ▲ [`build-1911`](../builds/build-1911.md): Weapon recoil gains a horizontal component. / Отдача оружия получает горизонтальную составляющую.
- 2006-08-18 ● [`build-2604`](../builds/build-2604.md): CSE_ALifeItemWeaponMagazined with fire mode becomes the parent of the shotgun class. / CSE_ALifeItemWeaponMagazined с режимом огня становится родителем класса дробовика.

**Weapon: mounted gun**
- 2004-05-08 ● [`build-1833`](../builds/build-1833.md): The mounted gun appears. / Появляется стационарное орудие.

**Weapon balance**
- 2004-05-09 ◆ [`build-1834-may`](../builds/build-1834-may.md): The AK74 loses hit power and recoil, pistols and rifles switch to the fire_wound hit type, and the Vintorez and LR300 are retuned. / АК74 теряет силу удара и отдачу, пистолеты и винтовки переходят на тип fire_wound, Винторез и LR300 перенастроены.
- 2007-01-25 ◆ [`build-2945`](../builds/build-2945.md): hit_power of most weapons is lowered and reworked across about 25 w_*.ltx files, then given four values per difficulty. / hit_power большинства оружия снижен и переработан примерно в 25 файлах w_*.ltx, затем разбит на четыре значения по сложностям.

**Dropped item lifetime**
- 2004-05-09 ◆ [`build-1834-may`](../builds/build-1834-may.md): Dropped weapons and grenades disappear after 60 s instead of 180 s. / Выброшенное оружие и гранаты исчезают через 60 с вместо 180 с.

**Weapon: L85**
- 2004-06-17 ● [`build-1842`](../builds/build-1842.md): The L85 with SUSAT and M203 is added. / Добавлена L85 с SUSAT и M203.

**Weapon: gauss rifle**
- 2004-06-17 ● [`build-1842`](../builds/build-1842.md): The gauss rifle is added. / Добавлена гаусс-винтовка.

**Weapon: knife**
- 2004-11-16 ◆ [`build-1964`](../builds/build-1964.md): The knife is free and equipped by default in multiplayer. / Нож в мультиплеере бесплатен и выдаётся по умолчанию.
- 2005-04-15 ● [`build-2205`](../builds/build-2205.md): The knife gets a back-stab (wound_2). / Нож получает удар в спину (wound_2).
- 2006-08-02 ◆ [`build-2588`](../builds/build-2588.md): WeaponKnife is rewritten. / WeaponKnife переписан.

**Binoculars**
- 2005-04-25 ● [`build-2215`](../builds/build-2215.md): Binoculars mark visible enemies with corner frames (CBinocularsVision). / Бинокль выделяет видимых врагов угловыми рамками (CBinocularsVision).

**Weapon: G36**
- 2005-08-11 ● [`build-2232`](../builds/build-2232.md): The G36 ([wpn_g36]) is added. / Добавляется G36 ([wpn_g36]).

**Flare device**
- 2007-06-28 ● [`build-2947-tail`](../builds/build-2947-tail.md): A new device w_flare.ltx (class WP_FLARE) is added. / Добавляется новое устройство w_flare.ltx (класс WP_FLARE).

## vehicles

```
                                   02  03  04  05  06  07  
Vehicle: car                         ●▲─▲▲─◆──●──●●        
Vehicle: helicopter                        ●▲▲──◆●         
Vehicle: mounted machine gun                     ●         
Vehicle: ZAZ                                     ●         
Vehicle: BTR                                     ●         
```

**Vehicle: car**
- 2002-08-24 ● [`build-1154`](../builds/build-1154.md): CCar (Niva) becomes drivable with steering, speed-dependent engine sound and its own camera. / CCar (Нива) становится управляемым: руление, звук двигателя по скорости и собственная камера.
- 2002-11-15 ▲ [`build-1233`](../builds/build-1233.md): The car gets three cameras (first-person, chase, free) and a retuned jeep. / У машины три камеры (от первого лица, сзади, свободная) и перенастроенный джип.
- 2003-05-09 ▲ [`build-1469`](../builds/build-1469.md): The actor can enter and drive a car through door bones and car impact damages characters. / Актёр может садиться в машину и вести её через кости дверей; удар машины наносит урон персонажам.
- 2003-08-19 ▲ [`build-1510`](../builds/build-1510.md): Cars get doors with ODE hinges and engine power and RPM from the car definition. / У машин появляются двери на шарнирах ODE, мощность и обороты двигателя берутся из описания машины.
- 2003-09-15 ▲ [`build-1537`](../builds/build-1537.md): Cars get an engine torque curve, fuel, gears and engine sounds. / Машины получают кривую момента двигателя, топливо, передачи и звуки двигателя.
- 2004-01-26 ▲ [`build-1851`](../builds/build-1851.md): Car headlights work. / Фары автомобиля заработали.
- 2004-02-24 ◆ [`build-1849`](../builds/build-1849.md): CVehicleCustom becomes the common base for the car and the helicopter; the helicopter code is split into camera, input and movement files. / CVehicleCustom становится общей базой для автомобиля и вертолёта; код вертолёта разбит на камеру, ввод и движение.
- 2004-11-16 ▲ [`build-1964`](../builds/build-1964.md): Cars take collision damage per bone, lose doors and wheels, smoke and explode, and save their state per door and wheel. / Автомобили получают повреждения от столкновений по костям, теряют двери и колёса, дымят и взрываются, состояние сохраняется по дверям и колёсам.
- 2004-11-16 ● [`build-1964`](../builds/build-1964.md): A car panel shows health, speed and engine revs. / Панель автомобиля показывает здоровье, скорость и обороты двигателя.
- 2005-07-27 ● [`build-2217`](../builds/build-2217.md): The car-mounted CarWeapon arrives. / Появляется оружие на машине CarWeapon.
- 2005-08-11 ▲ [`build-2232`](../builds/build-2232.md): CCar gets an engine sound state machine with start and stop sounds; the ZAZ wreck breaks into six parts. / CCar получает автомат звуков двигателя (запуск и остановка); остов ZAZ разваливается на шесть частей.
- 2005-10-25 ● [`build-2307`](../builds/build-2307.md): Kamaz, UAZ, Niva, TR13 and Mi-24 configs are added and tuned; CCar explodes into CPHDestroyable parts. / Добавлены и настраиваются конфиги Камаза, УАЗа, Нивы, TR13 и Ми-24; CCar взрывается на части CPHDestroyable.

**Vehicle: helicopter**
- 2004-02-19 ● [`build-1844`](../builds/build-1844.md): The first helicopter appears with a scripted motion path and engine sound. / Появляется первый вертолёт со скриптовым путём движения и звуком двигателя.
- 2004-05-08 ▲ [`build-1833`](../builds/build-1833.md): The helicopter patrols, hunts and fires rockets. / Вертолёт патрулирует, охотится и стреляет ракетами.
- 2004-05-09 ▲ [`build-1834-may`](../builds/build-1834-may.md): The helicopter patrol trajectory grows to 200 keys and minimum rocket attack distance drops to 15 m. / Траектория патруля вертолёта растёт до 200 ключей, минимальная дистанция атаки ракетами падает до 15 м.
- 2004-06-17 ▲ [`build-1842`](../builds/build-1842.md): The helicopter gets new movement code and Lua control. / Вертолёт получает новый код движения и управление из Lua.
- 2004-09-15 ▲ [`build-1902`](../builds/build-1902.md): The helicopter flies patrol paths, reports points and hits to Lua, carries an animated light, and smokes, spins and explodes when it dies. / Вертолёт летает по патрульным путям, сообщает Lua о точках и попаданиях, несёт анимированный свет и дымит, вращается и взрывается при гибели.
- 2005-04-15 ◆ [`build-2205`](../builds/build-2205.md): The helicopter is rewritten and scripted through bind_heli and heli_move. / Вертолёт переписан и управляется скриптами bind_heli и heli_move.
- 2005-07-27 ● [`build-2217`](../builds/build-2217.md): heli_combat.script drives helicopter attacks. / heli_combat.script управляет атаками вертолёта.

**Vehicle: mounted machine gun**
- 2005-07-27 ● [`build-2217`](../builds/build-2217.md): The stationary CWeaponStatMgun mounted machine gun arrives. / Появляется стационарный пулемёт CWeaponStatMgun.

**Vehicle: ZAZ**
- 2005-07-27 ● [`build-2217`](../builds/build-2217.md): CCar gets gear switching and per-wheel collision parameters for the new veh_zaz_u_01 config. / CCar получает переключение передач и параметры столкновения колёс; появляется конфиг veh_zaz_u_01.

**Vehicle: BTR**
- 2005-07-27 ● [`build-2217`](../builds/build-2217.md): The veh_btr_u_01 config for the BTR is added. / Добавляется конфиг БТР veh_btr_u_01.

## anomalies/artefacts

```
                                   02  03  04  05  06  07  
Anomaly framework                    ●───●─▲─●───▲▲        
Artefact: Mercury ball                ●                    
Anomaly: Mosquito Bald                 ●                   
Anomaly: Mincer                        ●                   
Detector                               ●───▲▲              
Artefact: Magnet                         ●                 
Artefacts: gravi, black drops, nee        ●                
Artefact merger                           ●                
Artefact system                           ▲─◆─●▲●          
Anomaly: amoeba                               ●            
Minefields                                    ●            
Yantar psy antenna                                ●        
Anomaly: no-gravity zone                          ●        
```

**Anomaly framework**
- 2002-08-28 ● [`build-1154`](../builds/build-1154.md): An anomaly zone effect with gray screen, FOV pulse, heartbeat and Geiger sounds appears. / Появляется эффект аномальной зоны: серый экран, пульсация FOV, сердцебиение и звуки счётчика Гейгера.
- 2003-08-19 ● [`build-1510`](../builds/build-1510.md): Six new anomaly classes appear: radiation, acid fog, galantine, burning fuzz, rusty hair and dead zone. / Появляются шесть новых классов аномалий: радиация, кислотный туман, «галантин», жгучий пух, ржавые волосы и мёртвая зона.
- 2004-02-03 ▲ [`build-1828`](../builds/build-1828.md): Anomalies track the objects inside them and get entrance sounds and particles. / Аномалии отслеживают объекты внутри и получают звуки и частицы входа.
- 2004-09-15 ● [`build-1902`](../builds/build-1902.md): Anomalies spawn artefacts and raise wind during a blowout, and the gravity anomaly gets new throw-in impulses. / Аномалии порождают артефакты и поднимают ветер во время выброса, гравитационная аномалия получает новые импульсы.
- 2005-08-11 ▲ [`build-2232`](../builds/build-2232.md): Anomaly zones split into weak, average, strong and killing sections built on ltx inheritance. / Аномальные зоны делятся на слабые, средние, сильные и убийственные секции на основе наследования ltx.
- 2005-10-25 ▲ [`build-2307`](../builds/build-2307.md): Zones get timed on/off and accumulate/awake phases. / Зоны получают циклы включения и выключения по времени и фазы накопления и пробуждения.

**Artefact: Mercury ball**
- 2002-11-14 ● [`build-1233`](../builds/build-1233.md): The first artefact, CMercuryBall, appears with server entity xrSE_MercuryBall. / Появляется первый артефакт CMercuryBall («ртутный шар») с серверной сущностью xrSE_MercuryBall.

**Anomaly: Mosquito Bald**
- 2003-03-05 ● [`build-1465`](../builds/build-1465.md): CCustomZone with sphere/box shapes and the first anomaly Mosquito Bald appear. / Появляются CCustomZone с формами «сфера/ящик» и первая аномалия «Комариная плешь».

**Anomaly: Mincer**
- 2003-03-05 ● [`build-1465`](../builds/build-1465.md): The Mincer anomaly appears. / Появляется аномалия «Мясорубка».

**Detector**
- 2003-03-05 ● [`build-1465`](../builds/build-1465.md): A simple detector with a buzzer appears. / Появляется простой детектор с зуммером.
- 2004-02-24 ▲ [`build-1849`](../builds/build-1849.md): Detectors beep with a frequency set per zone type and by distance. / Детекторы пищат с частотой, зависящей от типа зоны и расстояния.
- 2004-05-09 ▲ [`build-1834-may`](../builds/build-1834-may.md): Zones can be hidden from the detector and the detector learns the gravi zone. / Зоны можно скрывать от детектора, детектор узнаёт гравитационную зону.

**Artefact: Magnet**
- 2003-07-15 ● [`build-1475`](../builds/build-1475.md): The first artefact af_magnet appears with hover and detector response. / Появляется первый артефакт af_magnet: парение и отклик детектора.

**Artefacts: gravi, black drops, needles**
- 2003-10-17 ● [`build-1569`](../builds/build-1569.md): New artefacts (gravi, black drops, needles) appear. / Появляются новые артефакты (гравий, чёрные капли, иглы).

**Artefact merger**
- 2003-10-17 ● [`build-1569`](../builds/build-1569.md): An artefact merger appears. / Появляется устройство слияния артефактов.

**Artefact system**
- 2003-11-27 ▲ [`build-1610`](../builds/build-1610.md): An artefact merger and about ten artefact classes arrive. / Появляются слияние артефактов и около десяти классов артефактов.
- 2004-05-09 ◆ [`build-1834-may`](../builds/build-1834-may.md): Artefact particles pe00-pe02 are tried and then commented out. / Частицы артефактов pe00-pe02 пробуют и затем закомментируют.
- 2004-12-16 ● [`build-1994`](../builds/build-1994.md): Artefacts on the belt restore or drain health, power and radiation and absorb hits, with an artefact panel on the HUD. / Артефакты на поясе восстанавливают или отнимают здоровье, силы и радиацию и поглощают удары, на HUD появляется панель артефактов.
- 2005-01-22 ▲ [`build-2212`](../builds/build-2212.md): Blowouts throw out artefacts and new minefield and pre-dawn weather settings appear. / Выбросы выбрасывают артефакты, появляются новые настройки минных полей и предрассветной погоды.
- 2005-04-15 ● [`build-2205`](../builds/build-2205.md): Artefacts get an activation sequence. / Артефакты получают последовательность активации.

**Anomaly: amoeba**
- 2004-12-16 ● [`build-1994`](../builds/build-1994.md): The amoeba, hair and visual anomalies arrive. / Появляются аномалии амёба, волосы и визуальные аномалии.

**Minefields**
- 2004-12-16 ● [`build-1994`](../builds/build-1994.md): Minefields, explosive barrels and destroyable physics objects arrive. / Появляются минные поля, взрывающиеся бочки и разрушаемые физические объекты.

**Yantar psy antenna**
- 2005-10-25 ● [`build-2307`](../builds/build-2307.md): The Yantar psy antenna (sr_psy_antenna.script) is built. / Строится пси-антенна на Янтаре (sr_psy_antenna.script).

**Anomaly: no-gravity zone**
- 2005-10-25 ● [`build-2307`](../builds/build-2307.md): CNoGravityZone is added. / Добавляется зона нулевой гравитации CNoGravityZone.

## levels

```
                                   02  03  04  05  06  07  
Level: test maps                   ●────────────────●      
Level: Escape                               ●▲▲▲─────◆     
Level: Bar                                   ▲──▲────●─◆   
Level: Agroprom                              ▲▲▲────●●     
Level: Garbage                                ●▲▲          
Level: Dark Valley                              ▲▲───▲     
Level: Military                                 ▲          
Level: Bar arena                                 ●───▲     
Level: Pripyat                                   ●─────◆   
Level list                                       ◆         
Level: Yantar                                     ●──●     
Level: Dead City                                  ●        
Level: Sarcofag                                   ●▲─●     
Level: Lab X-18                                      ●     
Level: Rostok demo (l06)                             ●     
```

**Level: test maps**
- 2002-02-02 ● [`build-1097`](../builds/build-1097.md): Variants of the lev5_aztec test level appear in the build-1097 data. / В данных билда 1097 присутствуют варианты тестового уровня lev5_aztec.
- 2006-05-04 ● [`build-2559`](../builds/build-2559.md): The test level stason_test and sr_cutscene.script restrictor scheme are added. / Добавляются тестовый уровень stason_test и схема рестриктора sr_cutscene.script.

**Level: Escape**
- 2004-06-17 ● [`build-1842`](../builds/build-1842.md): The first trader quest is built on dialogs and tasks. / Первый квест торговца построен на диалогах и заданиях.
- 2004-08-09 ▲ [`build-1865`](../builds/build-1865.md): Escape gets raids, patrols, the dog Bobik, creaking-sound zones and a novice weapon quest. / Escape получает рейды, патрули, пса Бобика, зоны скрипов и квест новичка с оружием.
- 2004-09-15 ▲ [`build-1902`](../builds/build-1902.md): The Escape trader hands out artefact and document quests, wounded stalkers ask for medkits, and random news and scripted doors and swinging lamps appear. / Торговец Escape выдаёт квесты на артефакты и документы, раненые сталкеры просят аптечки, появляются случайные новости, скриптовые двери и качающиеся лампы.
- 2004-12-16 ▲ [`build-1994`](../builds/build-1994.md): The Escape tutorial takes shape: trader, Wolf's camp, the wounded stalker, the helicopter attack and level tips are scripted. / Складывается обучение на Escape: торговец, лагерь Волка, раненый сталкер, атака вертолёта и подсказки уровня заскриптованы.
- 2005-01-22 ▲ [`build-2212`](../builds/build-2212.md): The Escape tutorial gets dialogs, quest items and info portions. / Обучение на Escape получает диалоги, квестовые предметы и порции информации.
- 2006-08-18 ◆ [`build-2604`](../builds/build-2604.md): dialogs_escape.xml is pruned and reordered; the Krot band quest starts after Seryi dies at the Garbage. / dialogs_escape.xml сокращён и переупорядочен; квест банды Крота начинается после смерти Серого на Свалке.

**Level: Bar**
- 2004-08-09 ▲ [`build-1865`](../builds/build-1865.md): Bar scripts grow fast. / Скрипты уровня Bar быстро растут.
- 2004-09-24 ▲ [`build-1911`](../builds/build-1911.md): The bar gets scripted drinking and talking stalkers. / В баре появляются скриптовые пьющие и разговаривающие сталкеры.
- 2005-04-15 ▲ [`build-2205`](../builds/build-2205.md): The Bar gets Dolg, arena, barman and hunter quests. / Бар получает квесты Долга, арены, бармена и охотника.
- 2006-08-18 ● [`build-2604`](../builds/build-2604.md): 13 Freedom chasers in the Bar switch to walkers near the actor. / 13 вольновцев-преследователей в Баре переключаются на ходьбу рядом с актёром.
- 2006-08-21 ▲ [`build-2607`](../builds/build-2607.md): Kruglov gets a hand radio and PDA tips with voice; Freedom snipers switch to walkers near the actor. / Круглов получает рацию и подсказки на КПК с голосом; вольновские снайперы переключаются на ходьбу рядом с актёром.
- 2007-03-22 ◆ [`build-2947-patch1`](../builds/build-2947-patch1.md): dialogs_bar.xml (about 4500 lines) is rewritten. / dialogs_bar.xml (около 4500 строк) переписан.

**Level: Agroprom**
- 2004-08-09 ▲ [`build-1865`](../builds/build-1865.md): Agroprom scripts grow fast. / Скрипты уровня Agroprom быстро растут.
- 2004-12-16 ▲ [`build-1994`](../builds/build-1994.md): Agroprom gets gulags and jobs. / Agroprom получает гулаги и задания.
- 2005-01-22 ▲ [`build-2212`](../builds/build-2212.md): The Agroprom quests get dialogs and quest items. / Квесты Agroprom получают диалоги и квестовые предметы.
- 2006-05-04 ● [`build-2559`](../builds/build-2559.md): The Agroprom factory defence with Krot and waiting stalkers is scripted. / Скриптуется оборона завода на Агропроме с Кротом и ожидающими сталкерами.
- 2006-05-04 ● [`build-2559`](../builds/build-2559.md): e3 Agroprom levels enter game_levels.ltx and game_maps_single.ltx. / Уровни e3 Agroprom добавлены в game_levels.ltx и game_maps_single.ltx.
- 2006-08-18 ● [`build-2604`](../builds/build-2604.md): The Agroprom doctor wake-up is staged with sound, fade and a camera effector. / Поставлена сцена пробуждения у доктора на Агропроме со звуком, затемнением и эффектором камеры.

**Level: Garbage**
- 2004-10-18 ● [`build-1935`](../builds/build-1935.md): New Lua schemes add an assassin, a dramatic ambush scene and a raid on Garbage. / Новые Lua-схемы добавляют убийцу, драматическую сцену засады и рейд на Garbage.
- 2004-12-16 ▲ [`build-1994`](../builds/build-1994.md): Garbage gets gulags, raids, a helicopter crash and a factory battle. / Garbage получает гулаги, рейды, крушение вертолёта и бой на заводе.
- 2005-01-22 ▲ [`build-2212`](../builds/build-2212.md): The Garbage Duty and bandit scenes get dialogs, quest items and info portions. / Сцены Долга и бандитов на Garbage получают диалоги, квестовые предметы и порции информации.
- 2005-04-15 ▲ [`build-2205`](../builds/build-2205.md): Garbage and Radar get gulags. / Garbage и Radar получают гулаги.

**Level: Dark Valley**
- 2005-04-15 ▲ [`build-2205`](../builds/build-2205.md): Dark Valley gets the bandit camp, prisoner, escort and code locks. / Тёмная долина получает лагерь бандитов, пленника, сопровождение и кодовые замки.
- 2005-07-27 ▲ [`build-2217`](../builds/build-2217.md): Dark Valley gets the escort quest and ph_gate.script. / Тёмная долина получает квест сопровождения и ph_gate.script.
- 2006-08-04 ▲ [`build-2590`](../builds/build-2590.md): A dar_poltergeist_ring job is added to the Dark Valley lab. / В лабораторию Тёмной долины добавлена работа dar_poltergeist_ring.

**Level: Military**
- 2005-04-15 ▲ [`build-2205`](../builds/build-2205.md): Military gets the Freedom base. / Military получает базу Свободы.

**Level: Bar arena**
- 2005-07-27 ● [`build-2217`](../builds/build-2217.md): The Bar gets an arena and gulag_escape.script. / В Баре появляется арена и gulag_escape.script.
- 2006-08-02 ▲ [`build-2588`](../builds/build-2588.md): The Bar arena is built with bar_arena_* fights, teleports and a camera cutscene. / Построена арена в Баре: бои bar_arena_*, телепорты и сцена с камерой.

**Level: Pripyat**
- 2005-07-27 ● [`build-2217`](../builds/build-2217.md): Pripyat and the "aes" level get their first dialogs. / Припять и уровень «aes» получают первые диалоги.
- 2007-02-27 ◆ [`build-2947`](../builds/build-2947.md): Pripyat followers are switched to no_meet. / Последователи в Припяти переключены на no_meet.

**Level list**
- 2005-08-11 ◆ [`build-2232`](../builds/build-2232.md): The game.ltx level list moves from *_ai test levels to the full Agroprom, Dark Valley and Military. / Список уровней в game.ltx переходит от тестовых *_ai к полным Агропрому, Тёмной долине и Военным складам.

**Level: Yantar**
- 2005-10-25 ● [`build-2307`](../builds/build-2307.md): Yantar gets scientist and psy helmet dialogs. / Янтарь получает диалоги учёных и о пси-шлемах.
- 2006-08-02 ● [`build-2588`](../builds/build-2588.md): The Yantar sleep sequence with the yan_gluk effect and yantar_dream movie is built. / Создана последовательность сна на Янтаре с эффектом yan_gluk и роликом yantar_dream.
- 2006-08-04 ● [`build-2590`](../builds/build-2590.md): The yantar_help_scientist dialog and yantar_give_quest_artefact action are added; the quest item is af_cristall_flower. / Добавляются диалог yantar_help_scientist и действие yantar_give_quest_artefact; квестовый предмет — af_cristall_flower.

**Level: Dead City**
- 2005-10-25 ● [`build-2307`](../builds/build-2307.md): The first Dead City jail is scripted. / Скриптуется первая тюрьма Мёртвого города.

**Level: Sarcofag**
- 2005-10-25 ● [`build-2307`](../builds/build-2307.md): The Sarcofag level is started. / Начинается работа над уровнем Саркофаг.
- 2006-03-16 ▲ [`build-2571`](../builds/build-2571.md): The Sarcofag 2 finale is scripted. / Скриптуется финал Саркофага 2.
- 2006-08-02 ● [`build-2588`](../builds/build-2588.md): Sarcophagus Monolith generators and decoding lead to game_credits through movies. / Генераторы Монолита и декодирование в Саркофаге ведут к game_credits через ролики.

**Level: Lab X-18**
- 2006-08-02 ● [`build-2588`](../builds/build-2588.md): The Dark Valley lab X-18 gulags are written. / Написаны гулаги лаборатории X-18 в Тёмной долине.

**Level: Rostok demo (l06)**
- 2006-08-18 ● [`build-2604`](../builds/build-2604.md): The level l06_rostok_demo (level 166) is added. / Добавляется уровень l06_rostok_demo (уровень 166).

## story/quests

```
                                   02  03  04  05  06  07  
NPC: Trader                              ●◆───●─────●      
Dialogs and info portions                   ●              
Quests: task manager                        ●────●─●─●─●   
Characters and profiles                      ▲▲───◆─●──●   
Factions, communities and reputati            ●            
Stalker stories                                    ●       
Stashes                                                ●   
Story: Ending videos                                   ●   
```

**NPC: Trader**
- 2003-07-15 ● [`build-1475`](../builds/build-1475.md): A trader NPC with money, ranks, item prices and selling appears. / Появляется NPC-торговец с деньгами, рангами, ценами предметов и продажей.
- 2003-09-15 ● [`build-1537`](../builds/build-1537.md): A-Life humans trade with each other and with traders and population grows. / Люди в A-Life торгуют друг с другом и с торговцами, население растёт.
- 2003-10-28 ◆ [`build-1580`](../builds/build-1580.md): CAI_Trader becomes a CScriptMonster scripted trader. / CAI_Trader становится скриптовым монстром CScriptMonster — торговец управляется скриптом.
- 2004-10-18 ● [`build-1935`](../builds/build-1935.md): Traders keep a per-person relation table and stalkers get A-Life task actions. / Торговцы ведут таблицу отношений по персонам, сталкеры получают действия A-Life заданий.
- 2006-05-04 ● [`build-2559`](../builds/build-2559.md): CTraderAnimation is split out of the trader with script callbacks. / CTraderAnimation выделен из торговца со скриптовыми колбэками.

**Dialogs and info portions**
- 2004-06-17 ● [`build-1842`](../builds/build-1842.md): Phrase dialogs load from XML with Lua preconditions and actions, and info portions get string IDs. / Диалоги загружаются из XML с Lua-условиями и действиями, порции информации получают строковые ID.
- 2004-06-25 ● [`build-1850`](../builds/build-1850.md): A start-up S.O.S. info portion and PDA script are added. / Добавлены стартовая порция информации S.O.S. и скрипт КПК.

**Quests: task manager**
- 2004-06-17 ● [`build-1842`](../builds/build-1842.md): The first task objectives are checked by Lua functions. / Первые цели заданий проверяются Lua-функциями.
- 2005-07-27 ● [`build-2217`](../builds/build-2217.md): CGameTaskManager saves tasks with objective states. / CGameTaskManager сохраняет задания с состояниями целей.
- 2005-08-11 ▲ [`build-2232`](../builds/build-2232.md): Tasks get Lua complete/fail functors, a task_state callback, map hints and blue, green and red user spots. / Задания получают Lua-функторы завершения и провала, колбэк task_state, подсказки на карте и синие, зелёные и красные пользовательские метки.
- 2006-03-16 ● [`build-2571`](../builds/build-2571.md): task_manager.script becomes a random quest generator with per-vendor dialogs and eliminate-camp, kill-stalker and find-item tasks. / task_manager.script становится генератором случайных заданий с диалогами у торговцев и задачами на зачистку лагеря, убийство сталкера и поиск предмета.
- 2006-08-02 ● [`build-2588`](../builds/build-2588.md): task_1..task_20 scripts let testers jump to story points. / Скрипты task_1..task_20 позволяют тестерам переходить к сюжетным точкам.
- 2007-01-25 ● [`build-2945`](../builds/build-2945.md): The PDA gets an active task and objective that the map pointer follows. / КПК получает активное задание и цель, за которой следует указатель на карте.
- 2007-01-25 ◆ [`build-2945`](../builds/build-2945.md): task_manager.script is rewritten with registered targets, status values, saved random tasks, priorities and time limits. / task_manager.script переписан: зарегистрированные цели, статусы, сохраняемые случайные задания, приоритеты и лимиты времени.
- 2007-02-19 ◆ [`build-2939`](../builds/build-2939.md): Many money rewards become artefacts and weapons, with longer time limits. / Многие денежные награды заменены на артефакты и оружие, лимиты времени увеличены.

**Characters and profiles**
- 2004-09-06 ▲ [`build-1893`](../builds/build-1893.md): Character profiles split into specific characters with rank, reputation and community. / Профили персонажей разделяются на конкретных персонажей с рангом, репутацией и сообществом.
- 2004-10-08 ▲ [`build-1925`](../builds/build-1925.md): Specific characters are picked by community, rank and reputation, and traders get an infinite-ammo flag. / Конкретные персонажи выбираются по сообществу, рангу и репутации, у торговцев появляется флаг бесконечных патронов.
- 2005-10-25 ◆ [`build-2307`](../builds/build-2307.md): Characters split into per-level character_desc_*.xml files with generated names and voice sets; game.ltx is split into six files. / Персонажи делятся на файлы character_desc_*.xml по уровням с генерируемыми именами и наборами голосов; game.ltx разбит на шесть файлов.
- 2006-05-04 ● [`build-2559`](../builds/build-2559.md): Monolith characters are added for Radar. / Для Радара добавлены персонажи Монолита.
- 2007-01-25 ● [`build-2945`](../builds/build-2945.md): About 110 sim_test_NNN profiles are added for the level selo_face. / Добавлено около 110 профилей sim_test_NNN для уровня selo_face.
- 2007-02-19 ◆ [`build-2939`](../builds/build-2939.md): NPC portraits move from grid coordinates to named textures (ui_npc_u_*). / Портреты NPC переходят от координат сетки к именованным текстурам (ui_npc_u_*).

**Factions, communities and reputation**
- 2004-10-18 ● [`build-1935`](../builds/build-1935.md): Character files split by stalkers, soldiers, Duty, Freedom, Monolith, killers and ecologists with novice to master ranks, and a community class appears. / Описания персонажей разделены на сталкеров, военных, Долг, Свободу, Монолит, киллеров и экологов с рангами от новичка до мастера, появляется класс сообщества.
- 2004-10-19 ◆ [`build-1936`](../builds/build-1936.md): Character descriptions move into one XML file per community and game_relations.ltx defines the communities. / Описания персонажей переносятся в XML-файл на каждое сообщество, game_relations.ltx определяет сообщества.
- 2004-11-16 ◆ [`build-1964`](../builds/build-1964.md): Relations are rebuilt around community ids, ranks and eight reputation levels, and a zombied community appears. / Отношения перестроены на id сообществ, ранги и восемь уровней репутации, появляется сообщество "зомбированные".

**Stalker stories**
- 2006-03-16 ● [`build-2571`](../builds/build-2571.md): 20 stalker stories are written (stories.xml). / Написано 20 историй сталкеров (stories.xml).

**Stashes**
- 2007-01-25 ● [`build-2945`](../builds/build-2945.md): treasure_manager.script grows into hundreds of stashes on every level with community, rank and probability conditions. / treasure_manager.script вырастает в сотни тайников на каждом уровне с условиями по группировке, рангу и вероятности.
- 2007-02-19 ◆ [`build-2939`](../builds/build-2939.md): Stashes are reworked level by level with fewer artefacts and medkits and put wpn_vintorez into several. / Тайники переработаны по уровням: меньше артефактов и аптечек, винторез появляется в нескольких.

**Story: Ending videos**
- 2007-01-25 ● [`build-2945`](../builds/build-2945.md): Every ending and dream gets its own Theora video in ui_movies.xml. / Каждая концовка и сон получает собственное видео Theora в ui_movies.xml.

## UI

```
                                   02  03  04  05  06  07  
UI: fonts and text                    ◆─────────◆          
UI: Inventory                            ●─────────◆◆●─●   
Trade system                             ●─────────●       
UI: Loot boxes                            ●──────────●─●   
UI: PDA                                    ●●●●──●         
UI: HUD                                    ●──●●───●───●◆  
UI: Encyclopedia and diary                   ●─▲           
Controls and key bindings                    ●●●─●─────●   
UI: Main menu                                 ●────◆───●   
Localization (string tables)                  ●◆────◆◆─◆   
UI: Intro and tutorial videos                 ●✖   ●───●   
UI: Credits and game over                           ●●─●   
NPC: death loot                                      ●     
In-game patch download                                 ●   
```

**UI: fonts and text**
- 2002-12-06 ◆ [`build-1254`](../builds/build-1254.md): CGameFont is driven by font ini files with symbol coordinates and widths. / CGameFont управляется ini-файлами шрифтов с координатами символов и ширинами.
- 2005-04-25 ◆ [`build-2215`](../builds/build-2215.md): Text is laid out by new CUILine/CUISubLine with coloured parts and wrapping. / Текст теперь выкладывается новыми CUILine/CUISubLine с цветными фрагментами и переносом.

**UI: Inventory**
- 2003-07-15 ● [`build-1475`](../builds/build-1475.md): A new window-based UI and an inventory window with a cell grid and belt appear. / Появляется новая оконная система UI и окно инвентаря с сеткой ячеек и поясом.
- 2003-08-19 ▲ [`build-1510`](../builds/build-1510.md): A grid inventory with item icons and sizes appears. / Появляется инвентарь-сетка с иконками и размерами предметов.
- 2003-08-19 ● [`build-1510`](../builds/build-1510.md): 3D item models inside UI rectangles, edit boxes and an XML parser DLL for UI descriptions appear. / Появляются 3D-модели предметов в окнах UI, поля ввода и DLL разбора XML для описаний интерфейса.
- 2003-08-21 ● [`build-1512`](../builds/build-1512.md): Stalkers get a PDA inventory slot. / У сталкеров появляется слот КПК в инвентаре.
- 2006-03-16 ◆ [`build-2571`](../builds/build-2571.md): Inventory drag-and-drop is reworked into CUIDragItem and stacked CUICellItems. / Перетаскивание в инвентаре переделано на CUIDragItem и сгруппированные CUICellItem.
- 2006-05-04 ◆ [`build-2559`](../builds/build-2559.md): The inventory is rewritten around CUICellItem drag-and-drop lists; trade and car body windows move to grouped cell items. / Инвентарь переписан на списках CUICellItem с перетаскиванием; окна торговли и тайника машины используют группированные ячейки.
- 2006-08-02 ● [`build-2588`](../builds/build-2588.md): DETECTOR_SLOT and TORCH_SLOT are added to the inventory. / В инвентарь добавлены слоты детектора и фонаря.
- 2006-08-18 ◆ [`build-2604`](../builds/build-2604.md): The belt shrinks from 16 to 5 slots. / Пояс сокращается с 16 до 5 слотов.
- 2007-01-25 ● [`build-2945`](../builds/build-2945.md): Artefact parameters get their own panel (af_params.xml). / Параметры артефактов получают отдельную панель (af_params.xml).

**Trade system**
- 2003-08-19 ● [`build-1510`](../builds/build-1510.md): Trade events, a trader storage and a trade window appear. / Появляются торговые события, хранилище торговца и окно торговли.
- 2006-03-16 ● [`build-2571`](../builds/build-2571.md): CTradeParameters and trade_manager.script with per-faction trade_*.ltx lists; quest items cannot be sold. / CTradeParameters и trade_manager.script с торговыми списками trade_*.ltx для каждой фракции; квестовые предметы нельзя продать.

**UI: Loot boxes**
- 2003-10-17 ● [`build-1569`](../builds/build-1569.md): A car body loot window appears. / Появляется окно обыска трупов/кузова.
- 2006-08-02 ● [`build-2588`](../builds/build-2588.md): CInventoryBox adds loot boxes opened through the car body window. / CInventoryBox добавляет ящики с добычей, открываемые через окно CUICarBodyWnd.
- 2007-01-25 ● [`build-2945`](../builds/build-2945.md): xr_box.script fills physics boxes from ph_box_generic.ltx. / xr_box.script наполняет физические ящики по ph_box_generic.ltx.

**UI: PDA**
- 2004-01-26 ● [`build-1851`](../builds/build-1851.md): Info portions can be sent through the PDA and placed on the map with fog of war. / Порции информации можно передавать через КПК и размещать на карте с туманом войны.
- 2004-05-08 ● [`build-1833`](../builds/build-1833.md): NPC profiles and PDA dialogs appear. / Появляются профили NPC и диалоги КПК.
- 2004-08-09 ◆ [`build-1865`](../builds/build-1865.md): The PDA, maps, inventory and trade windows are redesigned. / КПК, карты, инвентарь и окна торговли переработаны.
- 2004-09-15 ▲ [`build-1902`](../builds/build-1902.md): The PDA gets flashing task and mail icons, contacts and a radar showing off-map marks as border arrows. / КПК получает мигающие значки заданий и почты, контакты и радар со стрелками для меток за пределами карты.
- 2004-09-30 ● [`build-1917`](../builds/build-1917.md): A game news registry and animated map locations appear. / Появляются реестр игровых новостей и анимированные метки на карте.
- 2004-10-18 ● [`build-1935`](../builds/build-1935.md): The PDA gets actor statistics, a stalker ranking tab and job items, and task objectives link to encyclopedia articles. / КПК получает статистику актёра, вкладку рейтинга сталкеров и задания, цели заданий ссылаются на статьи энциклопедии.
- 2005-07-27 ● [`build-2217`](../builds/build-2217.md): The PDA gets an events screen (CUIEventsWnd) with map zoom tools. / КПК получает экран событий (CUIEventsWnd) с инструментами масштабирования карты.
- 2005-08-11 ◆ [`build-2232`](../builds/build-2232.md): The map window is rebuilt around an action planner with animated and double-click zoom and a highlight-spot tool. / Окно карты перестроено вокруг планировщика действий с анимированным зумом, зумом по двойному клику и подсветкой точек.

**UI: HUD**
- 2004-02-24 ● [`build-1849`](../builds/build-1849.md): The HUD can be hidden and the zone map zoomed from the numpad. / HUD можно скрыть, а карту зоны приближать с цифровой клавиатуры.
- 2004-12-16 ● [`build-1994`](../builds/build-1994.md): A stance icon appears on the HUD. / На HUD появляется значок позы.
- 2005-01-22 ● [`build-2212`](../builds/build-2212.md): The stamina bar moves into the stance icon. / Полоса выносливости переносится в значок позы.
- 2006-03-16 ● [`build-2571`](../builds/build-2571.md): CActorStatisticMgr backs actor statistics and the stalkers ranking. / CActorStatisticMgr обеспечивает статистику актёра и рейтинг сталкеров.
- 2006-03-16 ● [`build-2571`](../builds/build-2571.md): The HUD moves to new ui_hud.xml textures with a stamina bar in the motion icon. / HUD переходит на новые текстуры ui_hud.xml с полосой выносливости в значке движения.
- 2007-01-25 ● [`build-2945`](../builds/build-2945.md): *_16.xml layouts cover inventory, PDA, ranking, multiplayer HUD and menus for 16:9. / Макеты *_16.xml покрывают инвентарь, КПК, рейтинг, HUD мультиплеера и меню для 16:9.
- 2007-06-28 ◆ [`build-2947-tail`](../builds/build-2947-tail.md): An old HUD layout and a stray copy of the system configs are removed. / Удалены старый макет HUD и лишняя копия системных конфигов.

**UI: Encyclopedia and diary**
- 2004-08-09 ● [`build-1865`](../builds/build-1865.md): Dialogs, info portions and encyclopedia articles load by index from XML and the first string tables appear in Russian and German. / Диалоги, порции информации и статьи энциклопедии грузятся по индексу из XML, появляются первые таблицы строк на русском и немецком.
- 2004-09-06 ● [`build-1893`](../builds/build-1893.md): The encyclopedia (zone, mutants, equipment, locations), the actor diary and XML game tasks appear. / Появляются энциклопедия (зона, мутанты, снаряжение, локации), дневник актёра и XML-задания.
- 2005-01-22 ▲ [`build-2212`](../builds/build-2212.md): A new encyclopedia has about a hundred weapon, ammo and anomaly articles with photos. / Новая энциклопедия содержит около сотни статей об оружии, патронах и аномалиях с фотографиями.

**Controls and key bindings**
- 2004-09-24 ● [`build-1911`](../builds/build-1911.md): Crouch can be toggled. / Приседание можно переключать.
- 2004-11-23 ● [`build-1971`](../builds/build-1971.md): The actor can sprint and weapons are hidden while sprinting. / Актёр может спринтовать, оружие убирается во время спринта.
- 2005-01-22 ● [`build-2212`](../builds/build-2212.md): The mouse wheel works in the UI. / Колесо мыши работает в интерфейсе.
- 2005-08-11 ● [`build-2232`](../builds/build-2232.md): The options get a key binding editor (CUIEditKeyBind). / В настройках появляется редактор привязки клавиш (CUIEditKeyBind).
- 2007-02-19 ● [`build-2939`](../builds/build-2939.md): A kb_crouch_toggle binding is added. / Добавлена привязка kb_crouch_toggle.
- 2007-02-27 ● [`build-2947`](../builds/build-2947.md): default_controls.ltx adds 56 default key bindings. / default_controls.ltx добавляет 56 стандартных привязок клавиш.

**UI: Main menu**
- 2004-11-16 ● [`build-1964`](../builds/build-1964.md): The save, load, main menu, new game and options dialogs are written in Lua, with a file-system API for scripts. / Диалоги сохранения, загрузки, главного меню, новой игры и опций написаны на Lua, скриптам доступен API файловой системы.
- 2004-11-23 ▲ [`build-1971`](../builds/build-1971.md): Main menu, options, new game, load and save dialogs share a base_dialog class and save lists show dates. / Главное меню, опции, новая игра, загрузка и сохранение используют общий класс base_dialog, списки сохранений показывают даты.
- 2004-12-16 ▲ [`build-1994`](../builds/build-1994.md): Lua menus get multiplayer find and create dialogs and an options dialog with profile, video, sound, game and controls tabs. / Lua-меню получает диалоги поиска и создания мультиплеерной игры и диалог опций с вкладками профиля, видео, звука, игры и управления.
- 2004-12-30 ▲ [`build-2008`](../builds/build-2008.md): The Lua main menu gets pages for a new game with difficulty buttons, load, save and multiplayer. / Главное меню на Lua получает страницы новой игры с кнопками сложности, загрузки, сохранения и мультиплеера.
- 2006-03-16 ◆ [`build-2571`](../builds/build-2571.md): The main menu becomes XML with the CUIMMShniaga widget and stereo music, drawn with post-processing. / Главное меню становится XML-основанным с виджетом CUIMMShniaga и стереомузыкой, рисуется с постобработкой.
- 2007-02-19 ◆ [`build-2939`](../builds/build-2939.md): Game-over effects open the main menu instead of disconnecting; aes_final_movie is added. / Эффекты game over открывают главное меню вместо отключения; добавлен aes_final_movie.
- 2007-03-22 ● [`build-2947-patch1`](../builds/build-2947-patch1.md): A main menu variant for a dead player (menu_main_single_dead) is added. / Добавлен вариант главного меню для погибшего игрока (menu_main_single_dead).

**Localization (string tables)**
- 2004-12-16 ● [`build-1994`](../builds/build-1994.md): English string tables appear next to the Russian ones. / Английские таблицы строк появляются рядом с русскими.
- 2005-01-22 ◆ [`build-2212`](../builds/build-2212.md): English string tables are translated and switched on. / Английские таблицы строк переведены и включены.
- 2006-05-04 ◆ [`build-2559`](../builds/build-2559.md): The string table switches to English with new text/eng files. / Таблица строк переключается на английский с новыми файлами text/eng.
- 2006-08-21 ◆ [`build-2607`](../builds/build-2607.md): System.ltx switches the string table from rus to eng. / System.ltx переключает таблицу строк с rus на eng.
- 2007-02-19 ◆ [`build-2939`](../builds/build-2939.md): [string_table] moves from System.ltx into localization.ltx; Italian string tables arrive. / [string_table] переезжает из System.ltx в localization.ltx; появляются итальянские таблицы строк.

**UI: Intro and tutorial videos**
- 2004-12-30 ● [`build-2008`](../builds/build-2008.md): AVI playback gets an alpha channel and an intro video plays at start-up. / Воспроизведение AVI получает альфа-канал, при старте играет вступительный ролик.
- 2005-01-28 ✖ [`build-2218`](../builds/build-2218.md): Intro video is tried through MCI and DirectShow, then turned off. / Вступительное видео пробуют через MCI и DirectShow, затем отключают.
- 2006-03-16 ● [`build-2571`](../builds/build-2571.md): CUIGameTutorial, renamed CUISequencer, plays tutorials and intro_gsc/intro_thq logos; -nointro skips them. / CUIGameTutorial (позже CUISequencer) проигрывает обучение и логотипы intro_gsc/intro_thq; ключ -nointro их пропускает.
- 2007-01-25 ● [`build-2945`](../builds/build-2945.md): The October presentation tutorials and the Escape tutorial chain are built. / Созданы обучающие подсказки октябрьской презентации и цепочка обучения на Кордоне.

**UI: Credits and game over**
- 2006-05-04 ● [`build-2559`](../builds/build-2559.md): A Lua game-over dialog and a credits sequence (ui_credits.xml) are written. / Написаны Lua-диалог окончания игры и титры (ui_credits.xml).
- 2006-08-21 ● [`build-2607`](../builds/build-2607.md): The end_logo sequence (intro_thq and intro_gsc videos, then game_over) runs when the professor leaves. / Последовательность end_logo (ролики intro_thq и intro_gsc, затем game_over) запускается, когда профессор уходит.
- 2007-02-19 ▲ [`build-2939`](../builds/build-2939.md): Full GSC staff roll and a THQ QA block are written into ui_credits.xml. / Полный список сотрудников GSC и блок THQ QA записаны в ui_credits.xml.
- 2007-02-27 ▲ [`build-2947`](../builds/build-2947.md): Credits are completed with localization, QA and CD Projekt names. / Титры дополнены именами локализаторов, тестеров и CD Projekt.
- 2007-03-22 ● [`build-2947-patch1`](../builds/build-2947-patch1.md): Full Russian credits are added. / Добавлены полные русские титры.

**NPC: death loot**
- 2006-08-02 ● [`build-2588`](../builds/build-2588.md): death_manager.script adds the NPC death-loot system. / death_manager.script добавляет систему выпадения предметов из убитых NPC.

**In-game patch download**
- 2007-03-22 ● [`build-2947-patch1`](../builds/build-2947-patch1.md): The options dialog gets a patch download page with progress bar and cancel button. / В диалоге настроек появляется страница загрузки патча с индикатором и кнопкой отмены.

## multiplayer

```
                                   02  03  04  05  06  07  
Networking core                     ◆◆────●─●────────●─◆   
Multiplayer: Deathmatch               ●────▲─────────◆     
Multiplayer: buy menu                 ●───●─●───◆────◆─◆   
Multiplayer: game-mode framework      ●                    
Multiplayer: Counter-Strike mode      ●                    
Multiplayer: spectator modes          ●──────●─────●       
Multiplayer: Team Deathmatch                ●─▲────▲       
Multiplayer: Artefact Hunt                  ●──────▲───●   
Multiplayer: dedicated server               ●───●●───◆     
Network demo and statistics                 ●─────●        
Multiplayer: CTF and assault modes           ✖             
Multiplayer: Last Standing                   ●             
Multiplayer: GameSpy and server br           ●───●─────●▲  
Multiplayer: CD-key and authentica           ●──●───●──●   
Multiplayer: chat and messages               ●▲●●─●        
Multiplayer: server administration            ●─◆          
Multiplayer: voting                           ●────●▲      
Multiplayer: anomaly sets                      ●           
Multiplayer: ranks and experience                ●●        
Multiplayer: PDA hunt                            ●         
Multiplayer: round flow                           ●        
Multiplayer: BonusPack content                         ●   
Multiplayer: maps                                      ◆   
```

**Networking core**
- 2002-05-19 ◆ [`build-1114`](../builds/build-1114.md): A new M_SPAWN network spawn protocol with server entities, respawn-point selection and custom events replaces the old spawn handling. / Новый сетевой протокол спауна M_SPAWN с серверными сущностями, выбором точек респауна и событиями заменяет прежнюю обработку.
- 2002-08-28 ◆ [`build-1154`](../builds/build-1154.md): Networking is split into xrServer and xrClient with server entities and ownership migration. / Сеть разделена на xrServer и xrClient с серверными сущностями и миграцией владения.
- 2003-11-27 ● [`build-1610`](../builds/build-1610.md): The -netsim switch uses the DirectPlay 8 network simulator. / Ключ -netsim включает сетевой симулятор DirectPlay 8.
- 2003-12-10 ▲ [`build-1623`](../builds/build-1623.md): Grenades and ammo are synced over the network and explosions occur on every client via GE_GRENADE_EXPLODE. / Гранаты и патроны синхронизируются по сети, взрывы происходят на всех клиентах через GE_GRENADE_EXPLODE.
- 2004-06-25 ● [`build-1850`](../builds/build-1850.md): A new M_EVENT_PACK message batches events. / Новое сообщение M_EVENT_PACK группирует события.
- 2006-08-18 ● [`build-2604`](../builds/build-2604.md): xrNetServer gets an INetLog packet log written to logs\net_cl_log.log. / xrNetServer получает лог пакетов INetLog в logs\net_cl_log.log.
- 2007-03-22 ◆ [`build-2947-patch1`](../builds/build-2947-patch1.md): se_zones.script stops reading and writing anomaly state in multiplayer. / se_zones.script перестаёт читать и записывать состояние аномалий в мультиплеере.

**Multiplayer: Deathmatch**
- 2002-11-12 ● [`build-1230`](../builds/build-1230.md): Game types single, deathmatch, CTF and assault with frag and time limits appear, plus server-side respawn. / Появляются типы игры: одиночная, deathmatch, CTF и assault с лимитами фрагов и времени и серверным респауном.
- 2002-12-06 ▲ [`build-1254`](../builds/build-1254.md): Deathmatch gets frag and time limits, a lobby player list and a round starting 10 s after pending. / Deathmatch получает лимиты фрагов и времени, список игроков в лобби и раунд, начинающийся через 10 с.
- 2004-02-24 ▲ [`build-1849`](../builds/build-1849.md): A new M_CLIENTREADY message makes a deathmatch round wait until all players have loaded the level. / Новое сообщение M_CLIENTREADY заставляет раунд дефматча ждать загрузки уровня всеми игроками.
- 2006-08-21 ◆ [`build-2607`](../builds/build-2607.md): Deathmatch starting money drops from 19500 to 500. / Стартовые деньги в дефматче падают с 19500 до 500.

**Multiplayer: buy menu**
- 2002-11-12 ● [`build-1230`](../builds/build-1230.md): A buy menu (PM, FORT, AK-74, LR-300, FN-2000) read from cs.ltx appears. / Появляется меню покупки (ПМ, FORT, AK-74, LR-300, FN-2000), читаемое из cs.ltx.
- 2003-12-16 ● [`build-1629`](../builds/build-1629.md): GE_INV_ACTION sends inventory actions to other clients. / Событие GE_INV_ACTION рассылает действия с инвентарём другим клиентам.
- 2004-05-08 ● [`build-1833`](../builds/build-1833.md): A buy menu with addons is added. / Добавлено меню покупок с аддонами.
- 2004-06-17 ▲ [`build-1842`](../builds/build-1842.md): The buy menu charges money and outfits pick the skin; the UI moves to 1024x768. / Меню покупок списывает деньги, экипировка выбирает скин; UI переходит на 1024x768.
- 2004-06-25 ▲ [`build-1850`](../builds/build-1850.md): The buy menu gets addons, refunds and drag-and-drop items. / Меню покупок получает аддоны, возврат купленного и перетаскиваемые предметы.
- 2005-04-15 ◆ [`build-2205`](../builds/build-2205.md): The buy menu is rebuilt on CUIBag with autobuy. / Меню покупок перестроено на CUIBag с автопокупкой.
- 2006-08-02 ◆ [`build-2588`](../builds/build-2588.md): The new buy-menu windows CUIBagWnd and CUIBuyWnd with weapon groups and numbered items are written. / Написаны новые окна покупки CUIBagWnd и CUIBuyWnd с группами оружия и пронумерованными предметами.
- 2006-08-04 ▲ [`build-2590`](../builds/build-2590.md): Ammo fitting weapons in slots blinks and item rank and team texture are shown in the buy window. / В окне покупки мигают подходящие патроны, показываются ранг предмета и текстура команды.
- 2006-08-18 ▲ [`build-2604`](../builds/build-2604.md): Ammo and grenades are bought onto the belt, and scopes, silencers and grenade launchers are handled as addons. / Патроны и гранаты покупаются на пояс, прицелы, глушители и подствольники обрабатываются как аддоны.
- 2006-08-21 ▲ [`build-2607`](../builds/build-2607.md): CUIBuyWnd buys and price-checks scopes, silencers and grenade launchers. / CUIBuyWnd покупает аддоны (прицелы, глушители, подствольники) и проверяет их цену.
- 2007-01-25 ◆ [`build-2945`](../builds/build-2945.md): Andy writes a new buy menu with tabs, F1-F4 presets and quick addon buttons. / Andy пишет новое меню покупки с вкладками, пресетами F1–F4 и кнопками быстрых аддонов.

**Multiplayer: game-mode framework**
- 2002-12-06 ● [`build-1254`](../builds/build-1254.md): Server game classes game_sv_Single/Deathmatch/CS created from the connect options string with rounds, teams and money replication. / Серверные классы игры game_sv_Single/Deathmatch/CS создаются из строки опций подключения; раунды, команды и деньги реплицируются.

**Multiplayer: Counter-Strike mode**
- 2002-12-06 ● [`build-1254`](../builds/build-1254.md): Team mode CS appears with $1000 start money, buy menu, team bases and artefacts carried to a cask. / Появляется командный режим CS: $1000 стартовых денег, меню покупки, базы команд и артефакты, переносимые в ларь.
- 2002-12-17 ▲ [`build-1265`](../builds/build-1265.md): CS gets team actor classes, ammo purchases, start weapons per team and rounds ending when a team is wiped out. / CS получает классы актёров команд, покупку патронов, стартовое оружие команд и конец раунда при уничтожении команды.

**Multiplayer: spectator modes**
- 2002-12-17 ● [`build-1265`](../builds/build-1265.md): CSpectator is spawned for a killed player with four cameras following living team members. / Для убитого игрока создаётся CSpectator с четырьмя камерами, следящими за живыми членами команды.
- 2004-09-06 ● [`build-1893`](../builds/build-1893.md): Deathmatch gets a spectator mode. / В дефматче появляется режим наблюдателя.
- 2006-03-16 ● [`build-2571`](../builds/build-2571.md): Server-controlled spectator cameras are added. / Добавлены камеры наблюдателя, управляемые сервером.

**Multiplayer: Team Deathmatch**
- 2004-05-08 ● [`build-1833`](../builds/build-1833.md): Team deathmatch appears with team and skin selection and team base zones. / Появляется командный дефматч с выбором команды и скина и зонами баз.
- 2004-10-08 ▲ [`build-1925`](../builds/build-1925.md): Team deathmatch gets auto-balance. / Командный дефматч получает автобалансировку.
- 2006-03-16 ▲ [`build-2571`](../builds/build-2571.md): Team deathmatch gets an automatic team swap (sv_auto_team_swap). / Командный дефматч получает автоматическую смену команд (sv_auto_team_swap).

**Multiplayer: Artefact Hunt**
- 2004-05-08 ● [`build-1833`](../builds/build-1833.md): The Artefact Hunt game type appears. / Появляется режим Artefact Hunt.
- 2004-05-09 ▲ [`build-1834-may`](../builds/build-1834-may.md): Artefact Hunt gets the torch slot and its HUD hides its indicators. / Artefact Hunt получает слот фонаря, его HUD скрывает индикаторы.
- 2006-03-16 ▲ [`build-2571`](../builds/build-2571.md): Artefact Hunt gets paid respawns, item selling, a reinforcement timer and shielded bases. / Охота за артефактами получает платное возрождение, продажу предметов, таймер подкреплений и защищённые базы.
- 2007-01-25 ● [`build-2945`](../builds/build-2945.md): Artefact hunt gets an artefact slot (kb_artefact). / Охота за артефактами получает слот артефакта (kb_artefact).

**Multiplayer: dedicated server**
- 2004-05-08 ● [`build-1833`](../builds/build-1833.md): Networking moves into the xrNetServer DLL and a -dedicated server mode skips rendering. / Сеть переезжает в DLL xrNetServer, режим -dedicated пропускает рендер.
- 2005-04-15 ● [`build-2205`](../builds/build-2205.md): -dedicated loads the stub xrD3D9-Null and the Stalker_net project builds a dedicated server. / -dedicated грузит заглушку xrD3D9-Null, проект Stalker_net собирает выделенный сервер.
- 2005-07-27 ● [`build-2217`](../builds/build-2217.md): -dedicated opens a windowed text console over a fuller xrD3D9-Null device. / Ключ -dedicated открывает оконную текстовую консоль поверх более полного устройства xrD3D9-Null.
- 2006-08-02 ◆ [`build-2588`](../builds/build-2588.md): The -dedicated switch is replaced by a compile-time DEDICATED_SERVER macro and *_Dedicated build configurations. / Ключ -dedicated заменён макросом DEDICATED_SERVER и конфигурациями сборки *_Dedicated.

**Network demo and statistics**
- 2004-05-09 ● [`build-1834-may`](../builds/build-1834-may.md): xrNetServer counts bytes sent, a smoothed bytes per second and blocked sends. / xrNetServer считает отправленные байты, сглаженные байты в секунду и заблокированные отправки.
- 2005-10-25 ● [`build-2307`](../builds/build-2307.md): Network demos can be recorded with -tdemo. / Сетевые демо можно записывать ключом -tdemo.

**Multiplayer: CTF and assault modes**
- 2004-08-09 ✖ [`build-1865`](../builds/build-1865.md): The CTF, assault and Counter-Strike-style modes are dropped. / Режимы CTF, assault и в стиле Counter-Strike отброшены.

**Multiplayer: Last Standing**
- 2004-09-06 ● [`build-1893`](../builds/build-1893.md): Andy writes the Lua Last Standing mode. / Andy пишет на Lua режим Last Standing.
- 2004-09-24 ▲ [`build-1911`](../builds/build-1911.md): The first Lua dialogs for Last Standing appear: character selection, score and round time header, list windows. / Появляются первые Lua-диалоги для Last Standing: выбор персонажа, шапка со счётом и временем раунда, списки.

**Multiplayer: GameSpy and server browser**
- 2004-09-24 ● [`build-1911`](../builds/build-1911.md): The GameSpy QR2 SDK is imported and the server reports to it; ports 5445-5545 are tried. / Импортирован GameSpy QR2 SDK, сервер отчитывается через него; перебираются порты 5445-5545.
- 2005-07-27 ● [`build-2217`](../builds/build-2217.md): The xrGameSpy project feeds CServerList with player lists, password and dedicated icons. / Проект xrGameSpy наполняет CServerList списками игроков, значками пароля и выделенного сервера.
- 2005-07-27 ● [`build-2217`](../builds/build-2217.md): The multiplayer menu is built from XML in Lua through CScriptXmlInit, with a map list, CD-key box and dedicated-server launch. / Меню мультиплеера строится из XML в Lua через CScriptXmlInit, со списком карт, полем CD-ключа и запуском выделенного сервера.
- 2007-01-25 ▲ [`build-2945`](../builds/build-2945.md): GameSpy SDK sources are imported, the CD key moves to gsCDKey and authentication switches to newauth/reauth. / Импортированы исходники GameSpy SDK, CD-ключ переходит на gsCDKey, аутентификация на newauth/reauth.
- 2007-02-27 ● [`build-2947`](../builds/build-2947.md): A master-server connection box and 41 mp_si_* server-info strings are added. / Добавлены окно подключения к мастер-серверу и 41 строка mp_si_* с информацией о сервере.
- 2007-06-28 ▲ [`build-2947-tail`](../builds/build-2947-tail.md): The main menu gets a multiplayer button, server filters and ping warnings. / В главном меню появляются кнопка мультиплеера, фильтры серверов и предупреждения о пинге.

**Multiplayer: CD-key and authentication**
- 2004-09-30 ● [`build-1917`](../builds/build-1917.md): The GameSpy CD-key SDK is imported and the server challenges clients for a key. / Импортирован GameSpy CD-key SDK, сервер запрашивает ключ у клиентов.
- 2005-04-15 ● [`build-2205`](../builds/build-2205.md): M_CL_AUTH compares data hashes against cheating. / M_CL_AUTH сравнивает хэши данных для защиты от читеров.
- 2005-04-25 ● [`build-2215`](../builds/build-2215.md): Connections gain M_AUTH_CHALLENGE with separate GameSpy CD-key and build-version checks. / Подключение получает M_AUTH_CHALLENGE с раздельными проверками CD-ключа GameSpy и версии сборки.
- 2006-05-04 ● [`build-2559`](../builds/build-2559.md): Clients can reconnect to xrServer, and remote actors are interpolated. / Клиенты могут переподключаться к xrServer, удалённые актёры интерполируются.
- 2007-02-19 ● [`build-2939`](../builds/build-2939.md): CD-key error boxes, ValidateCDKey, an update check and patch download dialogs are added. / Добавлены окна ошибок CD-ключа, ValidateCDKey, проверка обновлений и диалоги загрузки патча.

**Multiplayer: chat and messages**
- 2004-09-30 ● [`build-1917`](../builds/build-1917.md): A chat window with to-all and to-team modes appears, though sending is still a stub. / Появляется окно чата с режимами "всем" и "команде", но отправка пока заглушка.
- 2004-10-08 ▲ [`build-1925`](../builds/build-1925.md): Chat gets a log window and a team-filtered server message. / Чат получает окно журнала и серверное сообщение с фильтром по команде.
- 2005-01-22 ● [`build-2212`](../builds/build-2212.md): Multiplayer gets a game log window. / В мультиплеере появляется окно игрового журнала.
- 2005-04-15 ● [`build-2205`](../builds/build-2205.md): Kill messages show weapon and headshot icons and hit sectors appear on the map. / Сообщения об убийствах показывают значки оружия и хедшота, на карте появляются сектора попаданий.
- 2005-10-25 ● [`build-2307`](../builds/build-2307.md): A speech menu (CUISpeechMenu) is added. / Добавляется меню речевых команд (CUISpeechMenu).

**Multiplayer: server administration**
- 2004-10-18 ▲ [`build-1935`](../builds/build-1935.md): The server gets session passwords, friendly fire, kicking and player lists and can change level and game type; commands become sv_*. / Сервер получает пароли сессий, дружественный огонь, кик и списки игроков, умеет менять уровень и тип игры; команды переименованы в sv_*.
- 2004-10-19 ● [`build-1936`](../builds/build-1936.md): The network server starts IP ban support. / Сетевой сервер получает начальную поддержку банов по IP.
- 2005-04-25 ◆ [`build-2215`](../builds/build-2215.md): Multiplayer server options become console variables (sv_friendlyfire, sv_dmgblock, sv_voting_enabled) synchronised to clients. / Настройки сервера мультиплеера превращаются в консольные переменные (sv_friendlyfire, sv_dmgblock, sv_voting_enabled), синхронизируемые с клиентами.

**Multiplayer: voting**
- 2004-11-16 ● [`build-1964`](../builds/build-1964.md): Servers keep a ban list in banned.ltx, rotate maps, hold votes and draw indicators over friendly players. / Серверы ведут список банов в banned.ltx, ротируют карты, проводят голосования и рисуют индикаторы над союзниками.
- 2006-03-16 ● [`build-2571`](../builds/build-2571.md): A voting UI with CUIVotingCategory and CUIKickPlayer is added. / Добавляется интерфейс голосования (CUIVotingCategory, CUIKickPlayer).
- 2006-05-04 ▲ [`build-2559`](../builds/build-2559.md): Voting dialogs for changing the map, the weather and free text are added. / Добавлены диалоги голосования за смену карты, погоды и произвольный текст.

**Multiplayer: anomaly sets**
- 2005-01-28 ● [`build-2218`](../builds/build-2218.md): Multiplayer gets anomaly sets and new prices. / В мультиплеере появляются наборы аномалий и новые цены.

**Multiplayer: ranks and experience**
- 2005-07-27 ● [`build-2217`](../builds/build-2217.md): Weapon usage statistics are collected per team and saved as binary .wus files, read by the new xrStatisticConvert. / Статистика использования оружия собирается по командам и сохраняется в бинарные .wus-файлы, читаемые новым xrStatisticConvert.
- 2005-08-11 ● [`build-2232`](../builds/build-2232.md): Players gain experience and a rank (five ranks in mp_ranks.ltx) shown as a HUD icon, with per-rank weapon lists. / Игроки получают опыт и ранг (пять рангов в mp_ranks.ltx) с иконкой в HUD и списками оружия по рангам.
- 2005-08-11 ● [`build-2232`](../builds/build-2232.md): Kills in a row pay money and experience from mp_bonuses.ltx, shown by CUIMoneyIndicator. / Серии убийств приносят деньги и опыт по mp_bonuses.ltx, отображаемые CUIMoneyIndicator.
- 2005-10-25 ◆ [`build-2307`](../builds/build-2307.md): Ranks are renamed Novice, Experienced, Veteran and Legend, and Legend unlocks the Gauss rifle and RPG-7. / Ранги переименованы в Novice, Experienced, Veteran и Legend; Legend открывает винтовку Гаусса и РПГ-7.
- 2005-10-25 ● [`build-2307`](../builds/build-2307.md): CRestrictions limits item counts per rank. / CRestrictions ограничивает количество предметов по рангу.

**Multiplayer: PDA hunt**
- 2005-08-11 ● [`build-2232`](../builds/build-2232.md): Deathmatch gets a PDA hunt mode (sv_pda_hunt). / Дефматч получает режим охоты по КПК (sv_pda_hunt).

**Multiplayer: round flow**
- 2005-10-25 ● [`build-2307`](../builds/build-2307.md): Deathmatch gets a warm-up countdown (net_srv_warmuptime). / Дефматч получает обратный отсчёт разминки (net_srv_warmuptime).

**Multiplayer: BonusPack content**
- 2007-02-19 ● [`build-2939`](../builds/build-2939.md): extracontent.ltx adds BonusPack1 and BonusPack2 and four stalker_killer_mask skins. / extracontent.ltx добавляет BonusPack1 и BonusPack2 и четыре скина stalker_killer_mask.

**Multiplayer: maps**
- 2007-02-19 ◆ [`build-2939`](../builds/build-2939.md): fog_net is dropped from the multiplayer map lists. / fog_net убрана из списков карт мультиплеера.

## sound

```
                                   02  03  04  05  06  07  
Sound: EAX, occlusion and Doppler   ●───────●───●          
Sound: system core                    ◆◆──●▲──▲──────◆     
Sound: Ogg Vorbis                         ◆                
Monster: sounds and footsteps              ●─●─●           
Sound: OpenAL backend                       ◆◆             
Sound: environment and music                 ●───●         
Sound: NPC voice themes                       ◆            
Sound: weapon and explosion sounds              ●●─────▲   
```

**Sound: EAX, occlusion and Doppler**
- 2002-05-19 ● [`build-1114`](../builds/build-1114.md): Sound distance culling, ray-traced occlusion and Doppler effect are added. / Добавлены отсечение звука по дистанции, окклюзия по трассировке лучей и эффект Доплера.
- 2004-05-08 ● [`build-1833`](../builds/build-1833.md): EAX sound environments are added. / Добавлены звуковые окружения EAX.
- 2005-04-15 ● [`build-2205`](../builds/build-2205.md): xrSound loads a sound occlusion map level.som built in the Level Editor and scales AI hearing by max_ai_distance. / xrSound грузит карту звуковой окклюзии level.som из Level Editor и масштабирует слух ИИ по max_ai_distance.

**Sound: system core**
- 2002-12-06 ◆ [`build-1254`](../builds/build-1254.md): The sound system goes behind CSound_interface (xrSound). / Звуковая система спрятана за интерфейс CSound_interface (xrSound).
- 2003-03-24 ◆ [`build-1469`](../builds/build-1469.md): A new sound core xrSound.dll with environments, reverb/echo, occlusion and voice priority replaces direct DirectSound use. / Новое звуковое ядро xrSound.dll со средами, реверберацией/эхом, окклюзией и приоритетами голосов заменяет прямое использование DirectSound.
- 2003-12-16 ● [`build-1629`](../builds/build-1629.md): A hardware-acceleration sound mode (snd_acceleration) is added. / Добавлен режим аппаратного ускорения звука (snd_acceleration).
- 2004-02-03 ▲ [`build-1828`](../builds/build-1828.md): Sounds take flags instead of a loop switch so they can play in 2D; HUD shots are 2D. / Звуки принимают флаги вместо переключателя цикла и могут играть в 2D; выстрелы HUD - 2D.
- 2004-12-30 ▲ [`build-2008`](../builds/build-2008.md): 2D sounds follow the listener and culled sounds fade out. / 2D-звуки следуют за слушателем, отсечённые звуки затухают.
- 2006-08-02 ◆ [`build-2588`](../builds/build-2588.md): Sound.h gets esound_type, pause_emitters and snd_stats. / Sound.h получает esound_type, pause_emitters и snd_stats.

**Sound: Ogg Vorbis**
- 2003-11-27 ◆ [`build-1610`](../builds/build-1610.md): xrSound switches to Ogg Vorbis with an LRU decompression cache of 16 MB by default. / xrSound переходит на Ogg Vorbis с LRU-кэшем распаковки (по умолчанию 16 МБ).

**Monster: sounds and footsteps**
- 2004-02-10 ◆ [`build-1835`](../builds/build-1835.md): Monster sounds move to the shared sound player and Lua can read a monster's memory. / Звуки монстров переведены на общий проигрыватель, Lua может читать память монстра.
- 2004-02-24 ● [`build-1849`](../builds/build-1849.md): Monsters get a panic sound. / Монстры получают звук паники.
- 2004-09-24 ● [`build-1911`](../builds/build-1911.md): Monsters get a step manager for footsteps. / Монстры получают менеджер шагов для звуков шагов.
- 2005-01-28 ● [`build-2218`](../builds/build-2218.md): Monsters flee from dangerous sounds. / Монстры убегают от опасных звуков.

**Sound: OpenAL backend**
- 2004-06-17 ◆ [`build-1842`](../builds/build-1842.md): xrSound is split into a common core and two back ends, OpenAL with EAX and DirectSound, chosen with -openal. / xrSound разделён на общее ядро и два бэкенда, OpenAL с EAX и DirectSound, выбор ключом -openal.
- 2004-09-15 ◆ [`build-1902`](../builds/build-1902.md): OpenAL becomes the default sound back end (-dsound selects DirectSound). / OpenAL становится звуковым бэкендом по умолчанию (-dsound выбирает DirectSound).

**Sound: environment and music**
- 2004-09-15 ● [`build-1902`](../builds/build-1902.md): Stereo environment music and random ambient sounds play around the camera. / Стереофоновая музыка окружения и случайные фоновые звуки играют вокруг камеры.
- 2005-07-27 ● [`build-2217`](../builds/build-2217.md): CLevelSoundManager plays level static sounds and per-level music tracks. / CLevelSoundManager проигрывает статичные звуки уровня и музыку для каждого уровня.

**Sound: NPC voice themes**
- 2004-12-16 ◆ [`build-1994`](../builds/build-1994.md): NPC sounds move to recorded characters_voice themes. / Звуки NPC переходят на записанные темы characters_voice.

**Sound: weapon and explosion sounds**
- 2005-04-25 ● [`build-2215`](../builds/build-2215.md): Explosions muffle the sound and add a post-process (SndShockEffector). / Взрывы приглушают звук и добавляют постэффект (SndShockEffector).
- 2005-07-27 ● [`build-2217`](../builds/build-2217.md): Bullets whine as they fly past the player. / Пули свистят, пролетая мимо игрока.
- 2007-02-27 ▲ [`build-2947`](../builds/build-2947.md): Abakan, G36, AK-74U, Gauss, L85, SIG550, LR-300, Vintorez, MP5, BM-16 and TOZ-34 get their own reload sounds. / Абакан, G36, АК-74У, Гаусс, L85, SIG550, ЛР-300, Винторез, MP5, БМ-16 и ТОЗ-34 получают собственные звуки перезарядки.
- 2007-02-27 ▲ [`build-2947`](../builds/build-2947.md): SPAS-12, TOZ-34, BM-16, RG-6 and Winchester 1300 get their own shot, load and open/close sounds. / SPAS-12, ТОЗ-34, БМ-16, РГ-6 и Winchester 1300 получают собственные звуки выстрела, заряжания и открытия/закрытия.

## physics

```
                                   02  03  04  05  06  07  
Physics: ODE integration            ●●─────●◆────────●     
Physics: shells and skeleton objec    ●─────●              
Physics: character controller         ●                    
Game materials                         ●──◆                
Ragdoll                                ●●●──────●──────◆   
Hanging lamps                           ●──●               
Physics capture                          ●                 
Breakable and destroyable objects         ●───▲──▲         
Body flotation                            ●                
Ladders                                     ●─●            
Leg IK                                             ●       
Explosions and fuses                               ●       
```

**Physics: ODE integration**
- 2002-05-19 ● [`build-1114`](../builds/build-1114.md): A first test of an external rigid-body physics library (bkbase/bkphysix) is made. / Первая проба внешней библиотеки физики твёрдых тел (bkbase/bkphysix).
- 2002-08-14 ● [`build-1154`](../builds/build-1154.md): ODE physics arrives with CPHWorld, a triangle-list collider against the level and a hinge-2 jeep. / Приходит физика ODE: CPHWorld, коллайдер по списку треугольников уровня и джип на шарнирах hinge-2.
- 2004-01-26 ● [`build-1851`](../builds/build-1851.md): Physics objects can freeze and sleep below velocity thresholds, and their state is synced over the network. / Физические объекты могут замирать и засыпать при малой скорости, их состояние синхронизируется по сети.
- 2004-02-04 ◆ [`build-1829`](../builds/build-1829.md): ODE switches to the fast stepper with automatic disabling. / ODE переходит на быстрый шаговый решатель с автоотключением.
- 2004-02-10 ◆ [`build-1835`](../builds/build-1835.md): The ODE collision space becomes a quad tree sized from the level bounds. / Пространство коллизий ODE становится квадродеревом по границам уровня.
- 2004-02-19 ● [`build-1844`](../builds/build-1844.md): Physics time can be scaled with ph_timefactor and every game object can set up its own physics shell. / Время физики масштабируется через ph_timefactor, каждый игровой объект может создавать свою физ-оболочку.
- 2004-06-17 ◆ [`build-1842`](../builds/build-1842.md): Per-object ODE islands with the QuickStep solver are introduced. / Вводятся ODE-острова для каждого объекта с решателем QuickStep.
- 2006-08-02 ● [`build-2588`](../builds/build-2588.md): Physics gets a small-object collision class and a special ODE contact for the actor. / Физика получает класс столкновений мелких объектов и особый контакт ODE для актёра.

**Physics: shells and skeleton objects**
- 2002-11-12 ● [`build-1230`](../builds/build-1230.md): ODE physics shells for weapons and dummy objects and the first PhysicsShell interface appear. / Появляются физические оболочки ODE для оружия и объектов-пустышек и первый интерфейс PhysicsShell.
- 2004-06-25 ● [`build-1850`](../builds/build-1850.md): Physics skeleton objects get their own class and server entity (SPAWN_VERSION 65) and the car derives from it. / Физические скелетные объекты получают свой класс и серверную сущность (SPAWN_VERSION 65), автомобиль наследуется от него.

**Physics: character controller**
- 2002-12-06 ● [`build-1254`](../builds/build-1254.md): An ODE character controller (CPHCharacter) appears. / Появляется контроллер персонажа на ODE (CPHCharacter).

**Game materials**
- 2003-03-05 ● [`build-1465`](../builds/build-1465.md): Game materials (gamemtl.xr) with material pairs for sounds, marks and physics appear. / Появляются игровые материалы (gamemtl.xr) с парами материалов для звуков, следов и физики.
- 2003-12-10 ◆ [`build-1623`](../builds/build-1623.md): The game material library moves to gamemtl2.xr with flotation factor and sound occlusion. / Библиотека игровых материалов переходит на gamemtl2.xr с коэффициентом плавучести и звуковой окклюзией.

**Ragdoll**
- 2003-03-05 ● [`build-1465`](../builds/build-1465.md): An actor ragdoll built bone by bone with joints and limits appears. / Появляется рэгдолл актёра, собранный по костям с суставами и ограничениями.
- 2003-05-12 ● [`build-1472`](../builds/build-1472.md): A physics object with a full skeleton ragdoll appears. / Появляется физический объект с полным скелетным рэгдоллом.
- 2003-08-19 ● [`build-1510`](../builds/build-1510.md): CCharacterPhysicsSupport adds ragdolls for stalkers and monsters. / CCharacterPhysicsSupport добавляет рэгдоллы для сталкеров и монстров.
- 2005-04-25 ● [`build-2215`](../builds/build-2215.md): Corpses are placed by the new CPHActivationShape when ragdolls activate. / Трупы размещаются новым CPHActivationShape при активации рэгдоллов.
- 2007-01-25 ◆ [`build-2945`](../builds/build-2945.md): The physics step is halved to 0.01 and bodies move by ODE steps instead of teleporting. / Шаг физики уменьшен вдвое до 0.01, тела двигаются шагами ODE, а не телепортируются.

**Hanging lamps**
- 2003-05-09 ● [`build-1469`](../builds/build-1469.md): Hanging lamps with a light-animation library and physics appear. / Появляются подвесные лампы с библиотекой анимации света и физикой.
- 2003-05-12 ▲ [`build-1472`](../builds/build-1472.md): Hanging lamps get optional physics and mass and become A-Life objects. / Подвесные лампы получают физику и массу и становятся объектами A-Life.
- 2004-02-03 ● [`build-1828`](../builds/build-1828.md): Hanging lamps with health switch off when broken. / Подвесные лампы со здоровьем гаснут при разбивании.
- 2004-02-10 ◆ [`build-1835`](../builds/build-1835.md): Hanging lamps lose several properties (SPAWN_VERSION 49). / Подвесные лампы теряют ряд свойств (SPAWN_VERSION 49).

**Physics capture**
- 2003-09-15 ● [`build-1537`](../builds/build-1537.md): CPHCapture lets the actor and monsters grab physics objects. / CPHCapture позволяет актёру и монстрам захватывать физические объекты.

**Breakable and destroyable objects**
- 2003-10-28 ● [`build-1580`](../builds/build-1580.md): Breakable physics shells with fractures and a shell splitter appear. / Появляются разрушаемые физические оболочки с изломами и разделителем оболочек.
- 2003-11-27 ▲ [`build-1610`](../builds/build-1610.md): Breakable physics objects split into pieces with fracture limits from OGF bone data. / Разрушаемые объекты распадаются на части, пределы излома берутся из костей OGF.
- 2004-12-30 ▲ [`build-2008`](../builds/build-2008.md): Destroyable objects get immunities, sounds and particles, and cars can explode and keep their health in spawns. / Разрушаемые объекты получают иммунитеты, звуки и частицы, автомобили могут взрываться и хранят здоровье в спавне.
- 2005-08-11 ▲ [`build-2232`](../builds/build-2232.md): ExportSkeleton writes breakable-bone part groups validated by CKinematics::LL_Validate. / ExportSkeleton записывает группы частей ломаемых костей, проверяемые CKinematics::LL_Validate.

**Body flotation**
- 2003-12-10 ● [`build-1623`](../builds/build-1623.md): Body effectors with flotation drag appear. / Появляются эффекторы тел с сопротивлением плавучести.

**Ladders**
- 2004-06-17 ● [`build-1842`](../builds/build-1842.md): Ladder climbing appears. / Появляется лазание по лестницам.
- 2004-10-08 ● [`build-1925`](../builds/build-1925.md): Climbable objects and the first ODE ladder physics appear. / Появляются лазаемые объекты и первая ODE-физика лестниц.
- 2004-10-19 ◆ [`build-1936`](../builds/build-1936.md): Ladder climbing gets its own camera and better axis detection. / Лазание по лестницам получает собственную камеру и лучшее определение оси.

**Leg IK**
- 2006-03-16 ● [`build-2571`](../builds/build-2571.md): The first leg IK (CIKLimb) arrives. / Появляется первая версия IK ног (CIKLimb).

**Explosions and fuses**
- 2006-03-16 ● [`build-2571`](../builds/build-2571.md): Barrels and cars get timed fuses (CDelayedActionFuse) and explosions leave wallmarks. / Бочки и машины получают таймерные запалы (CDelayedActionFuse), взрывы оставляют следы на стенах.

## tools

```
                                   02  03  04  05  06  07  
xrLC: compiler pipeline            ●──◆───●───────●        
xrLC: lighting                     ●●───●▲●─●▲▲            
Level Editor                       ◆─●────●◆─────────◆     
Shader Editor                      ●                       
Particle Editor                     ●                      
Actor Editor                        ●                      
xrCompress archives                 ●─────────●            
Export plugins (Maya/Max)              ●──────────●──●     
Build tools (xrLuaCompiler, xrText        ●──────●         
Game graph and spawn builders              ▲──◆────●       
Lua profiler and debugger                   ●●───●●        
Mesh simplification (xrQSlim)                ●◆            
Installer and launcher                        ●            
Mod packages                                  ●            
Othello engine (bge)                          ●            
Benchmark mode                                 ●           
Project and source control                           ●──◆  
Debug tools                                            ◆   
```

**xrLC: compiler pipeline**
- 2002-02-02 ● [`build-1097`](../builds/build-1097.md): The first multithreaded compilation runs xrLC lighting and xrAI cover/light calculation in 8 worker threads. / Первая многопоточная компиляция уровней: освещение xrLC и расчёт укрытий и света xrAI идут в 8 потоках.
- 2002-11-12 ◆ [`build-1230`](../builds/build-1230.md): Game data moves from game\data to gamedata\. / Данные игры переезжают из game\data в gamedata\.
- 2003-10-06 ● [`build-1558`](../builds/build-1558.md): xrLC gets an adaptive hemisphere tesselation phase. / xrLC получает фазу адаптивной тесселяции для полусферического освещения.
- 2005-10-25 ● [`build-2307`](../builds/build-2307.md): xrLC writes a build quality into the level header and skips CFORM simplification and implicit lighting in draft builds. / xrLC записывает качество сборки в заголовок уровня и пропускает упрощение CFORM и неявное освещение в черновых сборках.

**xrLC: lighting**
- 2002-02-02 ● [`build-1097`](../builds/build-1097.md): New tool xrDO_Light lights detail-object slots from the collision form and build.prj lights. / Новый инструмент xrDO_Light освещает слоты объектов детализации по данным CFORM и источникам света из build.prj.
- 2002-05-19 ▲ [`build-1114`](../builds/build-1114.md): Lightmaps get one layer per procedural light, DXT5 atlases and 1024 size. / Лайтмапы получают отдельный слой на каждый процедурный источник, атласы DXT5 и размер 1024.
- 2002-05-19 ● [`build-1114`](../builds/build-1114.md): New DLL xrHemisphere provides hemisphere light directions shared by compilers. / Новая DLL xrHemisphere даёт направления полусферического освещения для компиляторов.
- 2003-05-09 ● [`build-1469`](../builds/build-1469.md): xrLC gets a -r2 mode with tangent basis, an R2 vertex format and hemisphere light precalculation instead of lightmaps. / xrLC получает режим -r2: касательный базис, формат вершин R2 и предрасчёт полусферического света вместо лайтмап.
- 2003-09-15 ▲ [`build-1537`](../builds/build-1537.md): xrLC splits lighting into rgb, hemisphere and sun channels in vertices and lightmaps. / xrLC разделяет освещение на каналы rgb, полусферы и солнца в вершинах и лайтмапах.
- 2003-10-17 ● [`build-1569`](../builds/build-1569.md): xrLC writes build.lights with static rgb, hemisphere and sun lights for detail lighting. / xrLC записывает build.lights со статическими источниками rgb, полусферы и солнца для освещения деталей.
- 2004-06-17 ● [`build-1842`](../builds/build-1842.md): xrLC gets a radiosity phase and OpenMesh quadric decimation of the collision form. / xrLC получает фазу радиосити и квадратичное упрощение формы коллизий через OpenMesh.
- 2004-09-06 ▲ [`build-1893`](../builds/build-1893.md): xrLC decimates the collision form with xrQSlim and tesselates geometry adaptively for hemisphere lighting. / xrLC упрощает форму коллизий через xrQSlim и адаптивно тесселирует геометрию для полусферического освещения.
- 2004-10-08 ▲ [`build-1925`](../builds/build-1925.md): xrLC gets adaptive tesselation for hemisphere lighting through xrQSlim. / xrLC получает адаптивную тесселяцию для полусферического освещения через xrQSlim.

**Level Editor**
- 2002-02-02 ◆ [`build-1097`](../builds/build-1097.md): The old C++Builder editor is replaced by a new tree with 145 VCL forms, detail-object editing and level.details export. / Старый редактор на C++Builder заменён новым деревом из 145 форм VCL с редактированием объектов детализации и экспортом level.details.
- 2002-08-28 ● [`build-1154`](../builds/build-1154.md): Editors get way points (patrol paths, jump points) and a light-animation library. / В редакторах появляются путевые точки (патрульные пути, точки прыжка) и библиотека анимации света.
- 2003-12-16 ◆ [`build-1629`](../builds/build-1629.md): The CSE_LevelPoint spawn entity is removed. / Сущность спауна CSE_LevelPoint удалена.
- 2003-12-19 ● [`build-1632`](../builds/build-1632.md): A core.bpg project group builds C++Builder versions of the core DLLs for editors. / Группа проектов core.bpg собирает версии базовых DLL на C++Builder для редакторов.
- 2004-02-03 ◆ [`build-1828`](../builds/build-1828.md): Alexmx rebuilds the editors around a shared ECore library with per-editor UI classes; the Actor Editor is a new project. / Alexmx перестраивает редакторы на общей библиотеке ECore с отдельными UI-классами; Actor Editor - новый проект.
- 2004-02-19 ▲ [`build-1844`](../builds/build-1844.md): The Level Editor saves each tool to its own file and plays object animations; the Particle Editor gets a text parser. / Level Editor сохраняет каждый инструмент в свой файл и проигрывает анимации объектов; Particle Editor получает текстовый парсер.
- 2006-08-02 ◆ [`build-2588`](../builds/build-2588.md): CDrawUtilities moves from the editors into xr_3da. / CDrawUtilities переносится из редакторов в xr_3da.

**Shader Editor**
- 2002-02-26 ● [`build-1114`](../builds/build-1114.md): The editor splits into LevelEditor, ShaderEditor (2002-02-26), ParticleEditor, ActorEditor and LevelOptions. / Редактор разделён на LevelEditor, ShaderEditor, ParticleEditor, ActorEditor и LevelOptions.

**Particle Editor**
- 2002-04-11 ● [`build-1114`](../builds/build-1114.md): ParticleEditor appears as a separate tool. / Появляется отдельный ParticleEditor.

**Actor Editor**
- 2002-04-29 ● [`build-1114`](../builds/build-1114.md): ActorEditor appears as a separate tool. / Появляется отдельный ActorEditor.

**xrCompress archives**
- 2002-06-01 ● [`build-1096`](../builds/build-1096.md): Tool xrCompress packs game data into .xrp archives and CLocatorAPI can index them. / Инструмент xrCompress упаковывает данные игры в архивы .xrp, а CLocatorAPI умеет их индексировать.
- 2004-11-23 ● [`build-1971`](../builds/build-1971.md): xrCompress packs differences against the game data with -dpack. / xrCompress упаковывает отличия от игровых данных ключом -dpack.

**Export plugins (Maya/Max)**
- 2003-03-05 ● [`build-1465`](../builds/build-1465.md): xrLC supports multi-use models (instanced geometry with own lighting and collision). / xrLC поддерживает мультиспользуемые модели (инстансная геометрия со своим освещением и коллизией).
- 2005-10-25 ● [`build-2307`](../builds/build-2307.md): xrPlugins collects Maya (up to 7.0), LightWave and 3ds Max 6 exporters. / xrPlugins объединяет экспортёры Maya (до 7.0), LightWave и 3ds Max 6.
- 2006-08-18 ● [`build-2604`](../builds/build-2604.md): Maya_Export80 and Maya_Material80 projects add Maya 7.0 export and material plugins. / Проекты Maya_Export80 и Maya_Material80 добавляют плагины экспорта и материалов для Maya 7.0.

**Build tools (xrLuaCompiler, xrTextureList)**
- 2003-10-17 ● [`build-1569`](../builds/build-1569.md): The console tool xrLuaCompiler syntax-checks game scripts. / Консольная утилита xrLuaCompiler проверяет синтаксис игровых скриптов.
- 2005-08-11 ● [`build-2232`](../builds/build-2232.md): The MFC tool xrTextureList with TGA preview and name filter is started. / Начат MFC-инструмент xrTextureList с предпросмотром TGA и фильтром по имени.

**Game graph and spawn builders**
- 2004-02-03 ▲ [`build-1828`](../builds/build-1828.md): The game graph merger sorts levels by id and checks them. / Слияние игрового графа сортирует уровни по id и проверяет их.
- 2004-10-18 ◆ [`build-1935`](../builds/build-1935.md): xrAI builds the game spawn from per-level constructors and writes it in chunks. / xrAI строит игровой спавн из конструкторов уровней и записывает его чанками.
- 2006-03-16 ● [`build-2571`](../builds/build-2571.md): CGameGraphBuilder and -m -rebuild are added to xrAI. / В xrAI добавлены CGameGraphBuilder и ключи -m -rebuild.

**Lua profiler and debugger**
- 2004-06-17 ● [`build-1842`](../builds/build-1842.md): A Lua script debugger talks to a separate MFC IDE with breakpoints, call stack and watches. / Отладчик Lua-скриптов работает с отдельной MFC IDE: точки останова, стек вызовов, наблюдение.
- 2004-09-06 ● [`build-1893`](../builds/build-1893.md): A lua_help console command lists exported classes and a Scintilla-based debugger IDE is built. / Консольная команда lua_help выводит экспортированные классы, создана IDE отладчика на Scintilla.
- 2004-09-15 ● [`build-1902`](../builds/build-1902.md): Zmey writes the first Russian Lua manual for designers. / Zmey пишет первое русское руководство по Lua для дизайнеров.
- 2004-09-24 ▲ [`build-1911`](../builds/build-1911.md): xrScriptDebugIde gets a Lua lexer, SourceSafe status, diff, find and replace and a function list. / xrScriptDebugIde получает лексер Lua, статус SourceSafe, diff, поиск и замену и список функций.
- 2005-07-27 ● [`build-2217`](../builds/build-2217.md): profiler.script, built on debug.sethook with a C++ profile_timer, profiles Lua code. / profiler.script на основе debug.sethook и C++ profile_timer профилирует Lua-код.
- 2005-10-25 ● [`build-2307`](../builds/build-2307.md): The Lua script debugger IDE xrScriptDbgIde.exe ships with the build. / С билдом поставляется IDE-отладчик Lua xrScriptDbgIde.exe.

**Mesh simplification (xrQSlim)**
- 2004-08-09 ● [`build-1865`](../builds/build-1865.md): xrQSlim is ported from QSlim. / xrQSlim портирован из QSlim.
- 2004-10-19 ◆ [`build-1936`](../builds/build-1936.md): xrQSlim becomes a library for sliding-window progressive meshes with a small C API. / xrQSlim становится библиотекой прогрессивных мешей со скользящим окном с небольшим C API.

**Installer and launcher**
- 2004-10-08 ● [`build-1925`](../builds/build-1925.md): A .NET Windows Forms launcher reads mod.inf and gets Russian resources and a benchmark form. / Лаунчер xrLauncher на .NET Windows Forms читает mod.inf, получает русские ресурсы и форму бенчмарка.
- 2004-10-18 ▲ [`build-1935`](../builds/build-1935.md): The launcher gets render and sound pages and a benchmark results form, and a constant-FPS mode makes demo playback repeatable. / Лаунчер получает страницы рендера и звука и форму результатов бенчмарка, режим постоянного FPS делает воспроизведение демо повторяемым.
- 2004-11-23 ● [`build-1971`](../builds/build-1971.md): A new MFC tool, xrUpdate, runs copy and execute tasks from a task tree. / Новый MFC-инструмент xrUpdate выполняет задачи копирования и запуска из дерева задач.
- 2004-12-16 ● [`build-1994`](../builds/build-1994.md): An InstallShield project starts. / Начат проект InstallShield.
- 2004-12-30 ▲ [`build-2008`](../builds/build-2008.md): An InstallShield setup with MSDE 2000 and a sql_config helper DLL starts. / Начат установщик InstallShield с MSDE 2000 и вспомогательной DLL sql_config.

**Mod packages**
- 2004-10-08 ● [`build-1925`](../builds/build-1925.md): The file system mounts archives with -pack so mods can ship as packages. / Файловая система монтирует архивы по ключу -pack, моды могут поставляться пакетами.

**Othello engine (bge)**
- 2004-12-30 ● [`build-2008`](../builds/build-2008.md): Dima's side project bge grows an Othello engine with minimax search. / Побочный проект Dima bge обзаводится движком Отелло с поиском минимакс.

**Benchmark mode**
- 2005-01-28 ● [`build-2218`](../builds/build-2218.md): A -batch_benchmark mode with a launcher form and looped demo playback records the renderer in the results. / Режим -batch_benchmark с формой лаунчера и зацикленным воспроизведением демо записывает рендер в результаты.

**Project and source control**
- 2006-08-02 ● [`build-2588`](../builds/build-2588.md): CLocatorAPI skips .svn folders, the first sign of Subversion next to SourceSafe. / CLocatorAPI пропускает папки .svn: первый признак Subversion рядом с SourceSafe.
- 2007-06-28 ◆ [`build-2947-tail`](../builds/build-2947-tail.md): xrstalker.vcproj is converted from Visual Studio 2003 to 2005. / xrstalker.vcproj конвертирован из Visual Studio 2003 в 2005.

**Debug tools**
- 2007-02-19 ◆ [`build-2939`](../builds/build-2939.md): The A-Life debug map spots are commented out. / Отладочные метки A-Life на карте закомментированы.

## scripting

```
                                   02  03  04  05  06  07  
SeeR scripting VM                     ✖                    
Lua scripting                           ●─●◆▲──◆◆─◆        
Logic schemes (xr_logic)                  ●───●●◆          
Lua game object API                        ▲               
Scripted UI                                  ●             
Script binders                                 ●           
LuaJIT                                            ●        
```

**SeeR scripting VM**
- 2002-11-12 ✖ [`build-1230`](../builds/build-1230.md): The SeeR scripting VM is removed. / Скриптовая виртуальная машина SeeR удалена.

**Lua scripting**
- 2003-06-18 ● [`build-1475`](../builds/build-1475.md): A draft of an AI script language (scripting.cpp) appears. / Появляется черновик языка скриптов для ИИ (scripting.cpp).
- 2003-10-06 ● [`build-1558`](../builds/build-1558.md): Lua scripting enters the game with script loading, error reporting and stalkers driven by scripts. / В игру входит скриптинг на Lua: загрузка скриптов, отчёты об ошибках и управление сталкерами из скриптов.
- 2003-10-17 ▲ [`build-1569`](../builds/build-1569.md): Lua scripts become threads of a shared virtual machine and can drive monsters, stalkers, cars and post-process effects. / Скрипты Lua становятся потоками общей виртуальной машины и управляют монстрами, сталкерами, машинами и постэффектами.
- 2003-12-03 ● [`build-1616`](../builds/build-1616.md): The first Lua class (Guardian) appears in military scripts. / Появляется первый класс Lua (Guardian) в военных скриптах.
- 2003-12-10 ▲ [`build-1623`](../builds/build-1623.md): Patrol paths are exported to Lua, callbacks for actions and a script_object entity appear. / Патрульные пути экспортируются в Lua, появляются колбэки действий и сущность script_object.
- 2004-01-26 ▲ [`build-1851`](../builds/build-1851.md): Lua callbacks, trader trade callbacks, weather and post-process effectors exported to Lua and a run_script console command appear. / Появляются Lua-колбэки, колбэки торговцев, экспорт погоды и постпроцесса в Lua и консольная команда run_script.
- 2004-02-03 ◆ [`build-1828`](../builds/build-1828.md): Lua errors now stop the game with a message and the core installs terminate handlers. / Ошибки Lua теперь останавливают игру с сообщением, ядро ставит обработчики terminate.
- 2004-05-08 ▲ [`build-1833`](../builds/build-1833.md): Scripts get namespaces, module() dependencies, a call-stack tracker and object binders. / Скрипты получают пространства имён, зависимости module(), трекер стека вызовов и привязки объектов.
- 2005-01-28 ◆ [`build-2218`](../builds/build-2218.md): About 80 old Lua scripts are deleted in one day, including the early monster AI, helicopter and Rostok scripts and lua_help.script. / За один день удалено около 80 старых Lua-скриптов, включая ранний ИИ монстров, скрипты вертолёта и Росток и lua_help.script.
- 2005-04-15 ◆ [`build-2205`](../builds/build-2205.md): module() is dropped, _G loads a .script on first use and callbacks go through set_callback. / module() убран, _G загружает .script при первом использовании, колбэки идут через set_callback.
- 2005-10-25 ◆ [`build-2307`](../builds/build-2307.md): Scripts move to Lua 5.1 syntax and the script engine runs an incremental GC every frame. / Скрипты переходят на синтаксис Lua 5.1, а скриптовый движок запускает инкрементальный сборщик мусора каждый кадр.

**Logic schemes (xr_logic)**
- 2003-10-28 ● [`build-1580`](../builds/build-1580.md): Designers write Lua scenes: guards, alarms, scripted dialogues, an artefact-merging script and a state-machine library. / Дизайнеры пишут сцены на Lua: охранники, тревоги, диалоги сталкеров, скрипт слияния артефактов и библиотека конечных автоматов.
- 2004-11-23 ▲ [`build-1971`](../builds/build-1971.md): New Lua schemes add campers, helicopters, spawners, outcasts and a secret lab killer. / Новые Lua-схемы добавляют кемперов, вертолёты, спаунеры, изгоев и убийцу из секретной лаборатории.
- 2004-12-16 ● [`build-1994`](../builds/build-1994.md): xr_logic switches NPC schemes by config sections and condition lists over info portions. / xr_logic переключает схемы NPC по секциям конфига и спискам условий на порциях информации.
- 2004-12-30 ◆ [`build-2008`](../builds/build-2008.md): About fifteen old NPC schemes are deleted and combat, death, wounded, rest and helicopter hunter become shared xr_logic schemes. / Около пятнадцати старых схем NPC удалены, бой, смерть, ранение, отдых и охотник на вертолёт становятся общими схемами xr_logic.
- 2005-01-28 ● [`build-2218`](../builds/build-2218.md): New Lua schemes cover idle, hit and impulse objects and surveillance cameras that track the actor. / Новые Lua-схемы: простаивающие, реагирующие на удар и импульс объекты и камеры наблюдения, следящие за актёром.
- 2005-04-15 ◆ [`build-2205`](../builds/build-2205.md): xr_companion replaces the xr_follower scheme. / Схема xr_companion заменяет xr_follower.

**Lua game object API**
- 2004-02-09 ▲ [`build-1834`](../builds/build-1834.md): Game objects expose ammo, best enemy, best hit and best sound; scripts can set hit and hearing callbacks. / Игровые объекты выдают патроны, лучшего врага, удар и звук; скрипты могут ставить колбэки попадания и слуха.

**Scripted UI**
- 2004-09-15 ● [`build-1902`](../builds/build-1902.md): CUIScriptWnd lets Lua build dialog windows, and windows, buttons, edit boxes, tab controls and progress bars are exported to Lua. / CUIScriptWnd позволяет строить диалоговые окна на Lua, окна, кнопки, поля ввода, вкладки и индикаторы экспортируются в Lua.

**Script binders**
- 2005-01-22 ● [`build-2212`](../builds/build-2212.md): The game saves the state of script binders and smart terrains. / Игра сохраняет состояние биндеров скриптов и смарт-террейнов.
- 2005-01-28 ◆ [`build-2218`](../builds/build-2218.md): Binders become bind_monster, bind_stalker, bind_physic_object and bind_restrictor around a new db registry. / Биндеры становятся bind_monster, bind_stalker, bind_physic_object и bind_restrictor вокруг нового реестра db.

**LuaJIT**
- 2005-10-25 ● [`build-2307`](../builds/build-2307.md): LuaJIT is imported as xrLUA_JIT with a -nojit switch. / LuaJIT импортирован как xrLUA_JIT с ключом -nojit.

## Cuts / Вырезанное

✖ the whole feature is gone / фича убрана целиком; ◆ a part of it is removed / убрана часть.

| Date | | Area | Feature | What happened | Что произошло |
|---|---|---|---|---|---|
| 2002-06-01 | ◆ | weapons | Weapon: pistols | The HPSA pistol class is removed again. | Класс пистолета HPSA снова удалён. |
| 2002-11-12 | ✖ | monsters | Monster: hen | The hen is removed. | Курица удалена. |
| 2002-11-12 | ✖ | scripting | SeeR scripting VM | The SeeR scripting VM is removed. | Скриптовая виртуальная машина SeeR удалена. |
| 2002-12-17 | ◆ | render | Render core architecture | This is the last DirectX 8 build in the collection. | Это последний билд на DirectX 8 в коллекции. |
| 2003-10-06 | ◆ | render | R1 renderer | R1 drops the D3D fixed-function lighting path. | R1 отказывается от фиксированного D3D-освещения. |
| 2003-12-16 | ◆ | tools | Level Editor | The CSE_LevelPoint spawn entity is removed. | Сущность спауна CSE_LevelPoint удалена. |
| 2004-02-19 | ◆ | render | R2 hardware paths and fallbacks | The NV3x MET path is removed from R2. | Путь NV3x (MET) удалён из R2. |
| 2004-02-19 | ◆ | engine | xrCore library | The -no_dp3, -novs, -multipass and -emu_fog command-line switches are removed. | Ключи командной строки -no_dp3, -novs, -multipass и -emu_fog удалены. |
| 2004-05-09 | ◆ | monsters | Monster AI: squads and morale | The squad attack algorithm of biting monsters is dropped. | Алгоритм групповой атаки кусающих монстров убран. |
| 2004-05-09 | ◆ | anomalies/artefacts | Artefact system | Artefact particles pe00-pe02 are tried and then commented out. | Частицы артефактов pe00-pe02 пробуют и затем закомментируют. |
| 2004-06-17 | ◆ | engine | Collision (xrCDB) | Simplification of the collision form is turned off again later. | Упрощение формы коллизий позднее снова отключено. |
| 2004-06-25 | ✖ | render | Anti-aliasing | Antialiasing is removed from device creation. | Антиалиасинг убран из создания устройства. |
| 2004-08-09 | ✖ | multiplayer | Multiplayer: CTF and assault modes | The CTF, assault and Counter-Strike-style modes are dropped. | Режимы CTF, assault и в стиле Counter-Strike отброшены. |
| 2004-09-30 | ◆ | render | R2 deferred renderer | The decompress pass and the non-FP16 path are removed from R2. | Из R2 удалены проход распаковки и путь без FP16. |
| 2004-09-30 | ◆ | AI/A-Life | Stalker: combat and grenades | About a thousand lines of old stalker combat actions are removed. | Удалено около тысячи строк старых боевых действий сталкеров. |
| 2004-12-30 | ◆ | scripting | Logic schemes (xr_logic) | About fifteen old NPC schemes are deleted and combat, death, wounded, rest and helicopter hunter become shared xr_logic schemes. | Около пятнадцати старых схем NPC удалены, бой, смерть, ранение, отдых и охотник на вертолёт становятся общими схемами xr_logic. |
| 2005-01-22 | ✖ | AI/A-Life | AI: old A* and FSM code | The old A* and FSM AI code is deleted from xrGame and stalkers react to grenades and avoid danger locations. | Старый код ИИ на A* и FSM удалён из xrGame, сталкеры реагируют на гранаты и избегают опасных мест. |
| 2005-01-28 | ◆ | scripting | Lua scripting | About 80 old Lua scripts are deleted in one day, including the early monster AI, helicopter and Rostok scripts and lua_help.script. | За один день удалено около 80 старых Lua-скриптов, включая ранний ИИ монстров, скрипты вертолёта и Росток и lua_help.script. |
| 2005-01-28 | ✖ | UI | UI: Intro and tutorial videos | Intro video is tried through MCI and DirectShow, then turned off. | Вступительное видео пробуют через MCI и DirectShow, затем отключают. |
| 2005-02-04 | ✖ | render | Particle system (old) | The old particle systems are removed and trees are drawn as static visuals with detail support. | Старые системы частиц удалены, деревья рисуются как статические визуалы с поддержкой деталей. |
| 2005-04-15 | ◆ | scripting | Logic schemes (xr_logic) | xr_companion replaces the xr_follower scheme. | Схема xr_companion заменяет xr_follower. |
| 2005-04-15 | ◆ | engine | Scheduler | CSheduler drops Win32 fibers for a time-sliced loop. | CSheduler отказывается от волокон Win32 в пользу цикла с квантами времени. |
| 2006-03-16 | ✖ | monsters | Monster: rat | The old rat AI is removed. | Старый ИИ крыс удалён. |
| 2006-03-16 | ✖ | render | xrParticles (old) | The old xrParticles_old library is deleted. | Старая библиотека xrParticles_old удалена. |
| 2007-02-19 | ◆ | multiplayer | Multiplayer: maps | fog_net is dropped from the multiplayer map lists. | fog_net убрана из списков карт мультиплеера. |
| 2007-02-19 | ◆ | tools | Debug tools | The A-Life debug map spots are commented out. | Отладочные метки A-Life на карте закомментированы. |
| 2007-03-22 | ◆ | multiplayer | Networking core | se_zones.script stops reading and writing anomaly state in multiplayer. | se_zones.script перестаёт читать и записывать состояние аномалий в мультиплеере. |
| 2007-06-28 | ◆ | UI | UI: HUD | An old HUD layout and a stray copy of the system configs are removed. | Удалены старый макет HUD и лишняя копия системных конфигов. |
