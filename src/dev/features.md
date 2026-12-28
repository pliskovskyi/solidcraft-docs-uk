<a id="features"></a>

# Можливості

Команди SolidCraft за категоріями, згенеровані за допомогою `cargo xtask features` з реєстру команд (`solidcraft-cli commands`). Заплановані команди позначені у відповідних рядках. Кожна команда виконується однаково з панелі інструментів, зі скрипта, через `solidcraft-cli exec <id> '<json>'`, канал керування та MCP; параметри описані в [довіднику команд](book/src/reference/commands.md) (`cargo xtask book`). Статус і плани: [Дорожня карта](../ROADMAP.md).

<a id="sketch"></a>

## Ескіз

| Команда | Id | Панель інструментів |
|---|---|---|
| Дуга з центру (**Center Point Arc**) | `sketch.arc.center_point` | ЕСКІЗ (**SKETCH**) › СТВОРИТИ (**CREATE**) |
| Дотична дуга (**Tangent Arc**) | `sketch.arc.tangent` | ЕСКІЗ › СТВОРИТИ |
| Дуга по 3 точках (**3-Point Arc**) | `sketch.arc.three_point` | ЕСКІЗ › СТВОРИТИ |
| 3D-дуга (**3D Arc**) | `sketch.arc3d` | – |
| Автообмеження (**AutoConstrain**) | `sketch.auto_constrain` | ЕСКІЗ › ОБМЕЖЕННЯ (**CONSTRAINTS**) |
| Автообмеження від бази (**AutoConstrain from Datum**) | `sketch.auto_constrain_from_datum` | ЕСКІЗ › ОБМЕЖЕННЯ |
| Автопроєкціювання ребер на посилання (**Auto-Project Edges on Reference**) | `sketch.auto_project` | – |
| Згладжувальна крива (**Blend Curve**) | `sketch.blend_curve` | ЕСКІЗ › ЗМІНИТИ (**MODIFY**) |
| Розірвати (**Break**) | `sketch.break` | ЕСКІЗ › ЗМІНИТИ |
| Розірвати зв’язок (**Break Link**) | `sketch.break_link` | – |
| 3D-пензель (**3D Brush**) (W) | `sketch.brush_3d` | – |
| Скасувати ескіз (**Cancel Sketch**) | `sketch.cancel` | ЕСКІЗ › ЗАВЕРШИТИ ЕСКІЗ (**FINISH SKETCH**) |
| Осьова лінія (**Centerline**) | `sketch.centerline` | ЕСКІЗ › СТВОРИТИ |
| Ланцюг (**Chain**) | `sketch.chain` | – |
| Фаска за відстанню та кутом (**Distance and Angle Chamfer**) | `sketch.chamfer.distance_angle` | ЕСКІЗ › ЗМІНИТИ |
| Фаска на рівну відстань (**Equal Distance Chamfer**) | `sketch.chamfer.equal_distance` | ЕСКІЗ › ЗМІНИТИ |
| Фаска на дві відстані (**Two Distance Chamfer**) | `sketch.chamfer.two_distance` | ЕСКІЗ › ЗМІНИТИ |
| Коло з центру за діаметром (**Center Diameter Circle**) (C) | `sketch.circle.center` | ЕСКІЗ › СТВОРИТИ |
| Коло по 3 точках (**3-Point Circle**) | `sketch.circle.three_point` | ЕСКІЗ › СТВОРИТИ |
| Коло з 3 дотичними (**3-Tangent Circle**) | `sketch.circle.three_tangent` | ЕСКІЗ › СТВОРИТИ |
| Коло по 2 точках (**2-Point Circle**) | `sketch.circle.two_point` | ЕСКІЗ › СТВОРИТИ |
| Коло з 2 дотичними (**2-Tangent Circle**) | `sketch.circle.two_tangent` | ЕСКІЗ › СТВОРИТИ |
| Конічна крива (**Conic Curve**) | `sketch.conic` | ЕСКІЗ › СТВОРИТИ |
| Обмежувач ескізу (**Sketch Constrainer**) | `sketch.constrainer` | ЕСКІЗ › СТВОРИТИ |
| Вздовж осі (**Along Axis**) | `sketch.constraint.along_axis` | – |
| Збіг (**Coincident**) | `sketch.constraint.coincident` | ЕСКІЗ › ОБМЕЖЕННЯ |
| Колінеарність (**Collinear**) | `sketch.constraint.collinear` | ЕСКІЗ › ОБМЕЖЕННЯ |
| Концентричність (**Concentric**) | `sketch.constraint.concentric` | ЕСКІЗ › ОБМЕЖЕННЯ |
| Кривизна (**Curvature**) | `sketch.constraint.curvature` | ЕСКІЗ › ОБМЕЖЕННЯ |
| Рівність (**Equal**) | `sketch.constraint.equal` | ЕСКІЗ › ОБМЕЖЕННЯ |
| Фіксація/Звільнення (**Fix/Unfix**) | `sketch.constraint.fix` | ЕСКІЗ › ОБМЕЖЕННЯ |
| Горизонтальність (**Horizontal**) | `sketch.constraint.horizontal` | ЕСКІЗ › ОБМЕЖЕННЯ |
| Горизонтальність/Вертикальність (**Horizontal/Vertical**) | `sketch.constraint.horizontal_vertical` | ЕСКІЗ › ОБМЕЖЕННЯ |
| Середня точка (**MidPoint**) | `sketch.constraint.midpoint` | ЕСКІЗ › ОБМЕЖЕННЯ |
| На площині (**On Plane**) | `sketch.constraint.on_plane` | – |
| Паралельність (**Parallel**) | `sketch.constraint.parallel` | ЕСКІЗ › ОБМЕЖЕННЯ |
| Перпендикулярність (**Perpendicular**) | `sketch.constraint.perpendicular` | ЕСКІЗ › ОБМЕЖЕННЯ |
| Багатокутник (**Polygon**) | `sketch.constraint.polygon` | ЕСКІЗ › ОБМЕЖЕННЯ |
| Симетрія (**Symmetry**) | `sketch.constraint.symmetry` | ЕСКІЗ › ОБМЕЖЕННЯ |
| Дотичність (**Tangent**) | `sketch.constraint.tangent` | ЕСКІЗ › ОБМЕЖЕННЯ |
| Вертикальність (**Vertical**) | `sketch.constraint.vertical` | ЕСКІЗ › ОБМЕЖЕННЯ |
| Звичайна/Допоміжна (**Normal/Construction**) (X) | `sketch.construction` | ЕСКІЗ › СТВОРИТИ |
| Допоміжна лінія (**Construction Line**) | `sketch.construction_line` | ЕСКІЗ › СТВОРИТИ |
| Допоміжна лінія під кутом (**Construction Line at Angle**) | `sketch.construction_line.angle` | ЕСКІЗ › СТВОРИТИ |
| Бісектриса кута (**Angle Bisector**) | `sketch.construction_line.bisector` | ЕСКІЗ › СТВОРИТИ |
| Горизонтальна допоміжна лінія (**Horizontal Construction Line**) | `sketch.construction_line.horizontal` | ЕСКІЗ › СТВОРИТИ |
| Паралельна допоміжна лінія (**Parallel Construction Line**) | `sketch.construction_line.parallel` | ЕСКІЗ › СТВОРИТИ |
| Перпендикулярна допоміжна лінія (**Perpendicular Construction Line**) | `sketch.construction_line.perpendicular` | ЕСКІЗ › СТВОРИТИ |
| Дотична в точці кривої (**Tangent at Curve Point**) | `sketch.construction_line.tangent_at` | ЕСКІЗ › СТВОРИТИ |
| Дотична через зовнішню точку (**Tangent through External Point**) | `sketch.construction_line.tangent_external` | ЕСКІЗ › СТВОРИТИ |
| Спільна дотична (**Common Tangent**) | `sketch.construction_line.tangent_two` | ЕСКІЗ › СТВОРИТИ |
| Вертикальна допоміжна лінія (**Vertical Construction Line**) | `sketch.construction_line.vertical` | ЕСКІЗ › СТВОРИТИ |
| Копіювати об’єкти ескізу (**Copy Sketch Entities**) | `sketch.copy` | – |
| Створити ескіз (**Create Sketch**) | `sketch.create` | ТВЕРДЕ ТІЛО (**SOLID**) › СТВОРИТИ |
| 3D-ескіз (**3D Sketch**) | `sketch.create3d` | – |
| Координатне перехрестя (**Coordinate Crosshairs**) | `sketch.crosshairs` | ЕСКІЗ › СТВОРИТИ |
| Вирізати об’єкти ескізу (**Cut Sketch Entities**) | `sketch.cut` | – |
| Видалити об’єкти ескізу (**Delete Sketch Entities**) | `sketch.delete` | – |
| Від’єднати точку ескізу (**Detach Sketch Point**) | `sketch.detach_point` | – |
| Розмір ескізу (**Sketch Dimension**) (D) | `sketch.dimension` | ЕСКІЗ › СТВОРИТИ |
| Перемістити текст розміру (**Move Dimension Text**) | `sketch.dimension_text` | – |
| Перетягнути геометрію ескізу (**Drag Sketch Geometry**) | `sketch.drag` | – |
| Завершити перетягування ескізу (**End Sketch Drag**) | `sketch.drag_end` | – |
| Накреслити геометрію ескізу з розмірами (**Draw Dimensioned Sketch Geometry**) | `sketch.draw.dimensioned` | – |
| Розмір креслення (**Drawing Size**) | `sketch.drawing_bounds` | – |
| Редагувати ескіз (**Edit Sketch**) | `sketch.edit` | – |
| Редагувати штрих (**Edit Stroke**) | `sketch.edit_ink` | – |
| Редагувати текст (**Edit Text**) | `sketch.edit_text` | – |
| Еліпс (**Ellipse**) | `sketch.ellipse` | ЕСКІЗ › СТВОРИТИ |
| Крива за рівнянням (**Equation Curve**) | `sketch.equation_curve` | ЕСКІЗ › СТВОРИТИ |
| Редагувати криву за рівнянням (**Edit Equation Curve**) | `sketch.equation_curve.edit` | – |
| Стерти штрих (**Erase Stroke**) (Shift+W) | `sketch.erase_ink` | – |
| Зберегти як DXF (**Save As DXF**) | `sketch.export_dxf` | – |
| Зберегти як SVG (**Save As SVG**) | `sketch.export_svg` | – |
| Подовжити (**Extend**) | `sketch.extend` | ЕСКІЗ › ЗМІНИТИ |
| Скруглення (**Fillet**) | `sketch.fillet` | ЕСКІЗ › ЗМІНИТИ |
| Завершити ескіз (**Finish Sketch**) | `sketch.finish` | ЕСКІЗ › ЗАВЕРШИТИ ЕСКІЗ |
| Завершити з автообмеженням (**Finish with AutoConstrain**) | `sketch.finish_auto_constrain` | ЕСКІЗ › ЗАВЕРШИТИ ЕСКІЗ |
| Вписати криві в переріз сітки (**Fit Curves to Mesh Section**) | `sketch.fit_curves_to_section` | ЕСКІЗ › СТВОРИТИ |
| Заморозити зв’язок (**Freeze Link**) | `sketch.freeze_link` | – |
| Значки обмежень (**Constraint Glyphs**) | `sketch.glyphs` | – |
| Включити 3D-геометрію (**Include 3D Geometry**) | `sketch.include_3d` | ЕСКІЗ › СТВОРИТИ |
| Нескінченна лінія (**Infinite Line**) | `sketch.infinite` | – |
| Вставити аеродинамічний профіль (**Insert Airfoil**) | `sketch.insert_airfoil` | ЕСКІЗ › ВСТАВИТИ (**INSERT**) |
| Вставити DXF (**Insert DXF**) | `sketch.insert_dxf` | ЕСКІЗ › ВСТАВИТИ |
| Вставити SVG (**Insert SVG**) | `sketch.insert_svg` | ЕСКІЗ › ВСТАВИТИ |
| Перевірити ескіз (**Inspect Sketch**) | `sketch.inspect` | ЕСКІЗ › ПЕРЕВІРКА (**INSPECT**) |
| Перетин (**Intersect**) | `sketch.intersect` | ЕСКІЗ › СТВОРИТИ |
| Крива перетину (**Intersection Curve**) | `sketch.intersection_curve` | ЕСКІЗ › СТВОРИТИ |
| Ізопараметрична крива (**Isoparametric Curve**) | `sketch.isoparametric_curve` | ЕСКІЗ › СТВОРИТИ |
| Лінія (**Line**) (L) | `sketch.line` | ЕСКІЗ › СТВОРИТИ |
| Лінія від середньої точки (**Midpoint Line**) | `sketch.line.midpoint` | ЕСКІЗ › СТВОРИТИ |
| 3D-лінія (**3D Line**) | `sketch.line3d` | – |
| Показати/Приховати проєкцію (**Show/Hide Projection**) | `sketch.link_visibility` | – |
| Вільні кінці (**Loose Ends**) | `sketch.loose_ends` | – |
| Зв’язати вільні кінці (**Tie Loose Ends**) | `sketch.loose_ends.tie` | – |
| Об’єднати лінії (**Merge Lines**) | `sketch.merge_lines` | ЕСКІЗ › ЗМІНИТИ |
| Дзеркальне відображення (**Mirror**) | `sketch.mirror` | ЕСКІЗ › МАСИВ (**PATTERN**) |
| Перемістити/Копіювати об’єкти ескізу (**Move/Copy Sketch Entities**) (M) | `sketch.move` | ЕСКІЗ › ЗМІНИТИ |
| Перемістити 3D-точку (**Move 3D Point**) | `sketch.move3d` | – |
| Перемістити штрих пензля (**Move Brush Stroke**) | `sketch.move_ink` | – |
| Перетягнути точку ескізу (**Drag Sketch Point**) | `sketch.move_point` | – |
| Перемістити точки ескізу (**Move Sketch Points**) | `sketch.move_points` | – |
| Зміщення (**Offset**) (O) | `sketch.offset` | ЕСКІЗ › ЗМІНИТИ |
| Розірвати зв’язок зміщення (**Break Offset Association**) | `sketch.offset.break` | – |
| Параметри палітри ескізу (**Sketch Palette Options**) | `sketch.options` | – |
| Вставити об’єкти ескізу (**Paste Sketch Entities**) | `sketch.paste` | – |
| Вставити штрихи (**Paste Strokes**) | `sketch.paste_ink` | – |
| Круговий масив (**Circular Pattern**) | `sketch.pattern.circular` | ЕСКІЗ › МАСИВ |
| Прямокутний масив (**Rectangular Pattern**) | `sketch.pattern.rectangular` | ЕСКІЗ › МАСИВ |
| Точка (**Point**) | `sketch.point` | ЕСКІЗ › СТВОРИТИ |
| Розділити криву (**Divide Curve**) | `sketch.point.divide` | ЕСКІЗ › СТВОРИТИ |
| 3D-точка (**3D Point**) | `sketch.point3d` | – |
| Описаний багатокутник (**Circumscribed Polygon**) | `sketch.polygon.circumscribed` | ЕСКІЗ › СТВОРИТИ |
| Багатокутник по ребру (**Edge Polygon**) | `sketch.polygon.edge` | ЕСКІЗ › СТВОРИТИ |
| Вписаний багатокутник (**Inscribed Polygon**) | `sketch.polygon.inscribed` | ЕСКІЗ › СТВОРИТИ |
| Проєкціювати (**Project**) (P) | `sketch.project` | ЕСКІЗ › СТВОРИТИ |
| Проєкціювати на поверхню (**Project To Surface**) | `sketch.project_to_surface` | ЕСКІЗ › СТВОРИТИ |
| Прямокутник з центру (**Center Rectangle**) | `sketch.rectangle.center` | ЕСКІЗ › СТВОРИТИ |
| Прямокутник від центру ребра (**Edge Center Rectangle**) | `sketch.rectangle.edge_center` | ЕСКІЗ › СТВОРИТИ |
| Прямокутник з округленими кутами (**Rounded Rectangle**) | `sketch.rectangle.rounded` | ЕСКІЗ › СТВОРИТИ |
| Прямокутник по 3 точках (**3-Point Rectangle**) | `sketch.rectangle.three_point` | ЕСКІЗ › СТВОРИТИ |
| Прямокутник по 2 точках (**2-Point Rectangle**) (R) | `sketch.rectangle.two_point` | ЕСКІЗ › СТВОРИТИ |
| Перевизначити площину ескізу (**Redefine Sketch Plane**) | `sketch.redefine` | – |
| Посилання ескізу (**Sketch References**) | `sketch.references` | – |
| Видалити проєкцію (**Remove Projection**) | `sketch.remove_link` | – |
| Відновити зв’язок (**Repair Link**) | `sketch.repair_link` | – |
| Замінити ескіз (**Replace Sketch**) | `sketch.replace` | – |
| Відновити зв’язок (**Resume Link**) | `sketch.resume_link` | – |
| Масштаб ескізу (**Sketch Scale**) | `sketch.scale` | ЕСКІЗ › ЗМІНИТИ |
| Масштабувати штрихи (**Scale Strokes**) | `sketch.scale_ink` | – |
| Дуговий паз із центру (**Center Point Arc Slot**) | `sketch.slot.arc_center` | ЕСКІЗ › СТВОРИТИ |
| Дуговий паз по трьох точках (**Three Point Arc Slot**) | `sketch.slot.arc_three_point` | ЕСКІЗ › СТВОРИТИ |
| Паз із центру (**Center Point Slot**) | `sketch.slot.center_point` | ЕСКІЗ › СТВОРИТИ |
| Паз від центру до центру (**Center to Center Slot**) | `sketch.slot.center_to_center` | ЕСКІЗ › СТВОРИТИ |
| Загальний паз (**Overall Slot**) | `sketch.slot.overall` | ЕСКІЗ › СТВОРИТИ |
| Виведення прив’язок (**Snap Inference**) | `sketch.snap` | – |
| Вирішити ескіз (**Solve Sketch**) | `sketch.solve` | – |
| Сплайн за контрольними точками з вузлами (**Control Point Spline with Knots**) | `sketch.spline.control_knots` | ЕСКІЗ › СТВОРИТИ |
| Сплайн за контрольними точками (**Control Point Spline**) | `sketch.spline.control_point` | ЕСКІЗ › СТВОРИТИ |
| Сплайн за контрольними точками (Ступінь 5) (**Control Point Spline (Degree 5)**) | `sketch.spline.control_point_5` | ЕСКІЗ › СТВОРИТИ |
| Додати контрольний багатокутник (**Add Control Polygon**) | `sketch.spline.control_polygon` | – |
| Сплайн за точками вписування (**Fit Point Spline**) | `sketch.spline.fit_point` | ЕСКІЗ › СТВОРИТИ |
| Вписати сплайн у межах допуску (**Fit Spline Within Tolerance**) | `sketch.spline.fit_tolerance` | ЕСКІЗ › СТВОРИТИ |
| Додати маркери дотичності (**Add Tangent Handles**) | `sketch.spline.handles` | – |
| Додати точку сплайна (**Add Spline Point**) | `sketch.spline.insert_point` | – |
| Видалити точку сплайна (**Remove Spline Point**) | `sketch.spline.remove_point` | – |
| Скинути маркери дотичності (**Reset Tangent Handles**) | `sketch.spline.reset_handles` | – |
| Змінити напрямок сплайна (**Reverse Spline Direction**) | `sketch.spline.reverse` | – |
| 3D-сплайн (**3D Spline**) | `sketch.spline3d` | – |
| 3D-сплайн за контрольними точками (**3D Control Point Spline**) | `sketch.spline3d.control_point` | – |
| Профіль обертання (**Spun Profile**) | `sketch.spun_profile` | ЕСКІЗ › СТВОРИТИ |
| Текст (**Text**) | `sketch.text` | ЕСКІЗ › СТВОРИТИ |
| Перемкнути Радіус / Діаметр (**Toggle Radius / Diameter**) | `sketch.toggle_diameter` | – |
| Перемкнути керований розмір (**Toggle Driven Dimension**) | `sketch.toggle_driven` | – |
| Трансформувати (**Transform**) (G) | `sketch.transform` | ЕСКІЗ › ЗМІНИТИ |
| Обрізати (**Trim**) (T) | `sketch.trim` | ЕСКІЗ › ЗМІНИТИ |
| Обрізати вздовж траєкторії (**Trim Along Path**) | `sketch.trim.path` | – |
| Відв’язати криву від групи обмежень (**Unlink Curve From Constraint Group**) | `sketch.unlink_curve_group` | – |
| Оновити посилання (**Update References**) | `sketch.update_references` | – |

<a id="solid-modelling"></a>

## Твердотільне моделювання

| Команда | Id | Панель інструментів |
|---|---|---|
| Вирівнювання (**Align**) | `solid.align` | ТВЕРДЕ ТІЛО (**SOLID**) › ЗМІНИТИ (**MODIFY**) |
| Заповнення границь (**Boundary Fill**) | `solid.boundary_fill` | ТВЕРДЕ ТІЛО › СТВОРИТИ (**CREATE**) |
| Обмежувальне тверде тіло (**Bounding Solid**) | `solid.bounding_solid` | ТВЕРДЕ ТІЛО › СТВОРИТИ |
| Паралелепіпед (**Box**) | `solid.box` | ТВЕРДЕ ТІЛО › СТВОРИТИ |
| Комірчаста сітка (**Cell Grid**) | `solid.cell_grid` | – |
| Фаска (**Chamfer**) | `solid.chamfer` | ТВЕРДЕ ТІЛО › ЗМІНИТИ |
| Спіраль (**Coil**) | `solid.coil` | ТВЕРДЕ ТІЛО › СТВОРИТИ |
| Об'єднання (**Combine**) | `solid.combine` | ТВЕРДЕ ТІЛО › ЗМІНИТИ |
| Конус (**Cone**) | `solid.cone` | ТВЕРДЕ ТІЛО › СТВОРИТИ |
| Циліндр (**Cylinder**) | `solid.cylinder` | ТВЕРДЕ ТІЛО › СТВОРИТИ |
| Виріз «собача кістка» (**Dogbone**) | `solid.dogbone` | ТВЕРДЕ ТІЛО › ЗМІНИТИ |
| Купол (**Dome**) | `solid.dome` | ТВЕРДЕ ТІЛО › СТВОРИТИ |
| Ухил (**Draft**) | `solid.draft` | ТВЕРДЕ ТІЛО › ЗМІНИТИ |
| Тиснення (**Emboss**) | `solid.emboss` | ТВЕРДЕ ТІЛО › СТВОРИТИ |
| Видавлювання (**Extrude**) (E) | `solid.extrude` | ТВЕРДЕ ТІЛО › СТВОРИТИ |
| Скруглення (**Fillet**) (F) | `solid.fillet` | ТВЕРДЕ ТІЛО › ЗМІНИТИ |
| Шипове з'єднання (**Finger Joint**) | `solid.finger_joint` | ТВЕРДЕ ТІЛО › ЗМІНИТИ |
| Отвір (**Hole**) (H) | `solid.hole` | ТВЕРДЕ ТІЛО › СТВОРИТИ |
| Лофт (**Loft**) | `solid.loft` | ТВЕРДЕ ТІЛО › СТВОРИТИ |
| Дзеркальне відображення (**Mirror**) | `solid.mirror` | ТВЕРДЕ ТІЛО › СТВОРИТИ |
| Перемістити/Копіювати (**Move/Copy**) (M) | `solid.move` | ТВЕРДЕ ТІЛО › ЗМІНИТИ |
| Зміщення грані (**Offset Face**) | `solid.offset_face` | ТВЕРДЕ ТІЛО › ЗМІНИТИ |
| Круговий масив (**Circular Pattern**) | `solid.pattern.circular` | ТВЕРДЕ ТІЛО › СТВОРИТИ |
| Масив уздовж траєкторії (**Pattern on Path**) | `solid.pattern.path` | ТВЕРДЕ ТІЛО › СТВОРИТИ |
| Прямокутний масив (**Rectangular Pattern**) | `solid.pattern.rectangular` | ТВЕРДЕ ТІЛО › СТВОРИТИ |
| Труба (**Pipe**) | `solid.pipe` | ТВЕРДЕ ТІЛО › СТВОРИТИ |
| Натиснути/Потягнути (**Press Pull**) (Q) | `solid.press_pull` | ТВЕРДЕ ТІЛО › ЗМІНИТИ |
| Видалити (**Remove**) | `solid.remove` | ТВЕРДЕ ТІЛО › ЗМІНИТИ |
| Замінити грань (**Replace Face**) | `solid.replace_face` | ТВЕРДЕ ТІЛО › ЗМІНИТИ |
| Обертання (**Revolve**) | `solid.revolve` | ТВЕРДЕ ТІЛО › СТВОРИТИ |
| Ребро жорсткості (**Rib**) | `solid.rib` | ТВЕРДЕ ТІЛО › СТВОРИТИ |
| Масштаб (**Scale**) | `solid.scale` | ТВЕРДЕ ТІЛО › ЗМІНИТИ |
| Оболонка (**Shell**) | `solid.shell` | ТВЕРДЕ ТІЛО › ЗМІНИТИ |
| Сфера (**Sphere**) | `solid.sphere` | ТВЕРДЕ ТІЛО › СТВОРИТИ |
| Розділити тіло (**Split Body**) | `solid.split_body` | ТВЕРДЕ ТІЛО › ЗМІНИТИ |
| Розділити грань (**Split Face**) | `solid.split_face` | ТВЕРДЕ ТІЛО › ЗМІНИТИ |
| Протягування (**Sweep**) | `solid.sweep` | ТВЕРДЕ ТІЛО › СТВОРИТИ |
| Виступ і паз (**Tab and Slot**) | `solid.tab_slot` | – |
| Різьба (**Thread**) | `solid.thread` | ТВЕРДЕ ТІЛО › СТВОРИТИ |
| Тор (**Torus**) | `solid.torus` | ТВЕРДЕ ТІЛО › СТВОРИТИ |
| Трансформувати грань (**Transform Face**) | `solid.transform_face` | ТВЕРДЕ ТІЛО › ЗМІНИТИ |
| Перетинка (**Web**) | `solid.web` | ТВЕРДЕ ТІЛО › СТВОРИТИ |

<a id="surfaces"></a>

## Поверхні

| Команда | Id | Панель інструментів |
|---|---|---|
| Змішування поверхонь (**Blend Surface**) | `surface.blend` | ПОВЕРХНЯ (**SURFACE**) › СТВОРИТИ (**CREATE**) |
| Гранична поверхня (**Boundary Surface**) | `surface.boundary` | ПОВЕРХНЯ › СТВОРИТИ |
| Фаска поверхні (**Surface Chamfer**) | `surface.chamfer` | ПОВЕРХНЯ › ЗМІНИТИ (**MODIFY**) |
| Подовжити (**Extend**) | `surface.extend` | ПОВЕРХНЯ › ЗМІНИТИ |
| Видавлювання поверхні (**Surface Extrude**) | `surface.extrude` | ПОВЕРХНЯ › СТВОРИТИ |
| Згладжування поверхні (**Fair Surface**) | `surface.fair` | ПОВЕРХНЯ › ЗМІНИТИ |
| Скруглення поверхні (**Surface Fillet**) | `surface.fillet` | ПОВЕРХНЯ › ЗМІНИТИ |
| Лофт поверхні (**Surface Loft**) | `surface.loft` | ПОВЕРХНЯ › СТВОРИТИ |
| Узгодження поверхонь (**Match Surface**) | `surface.match` | ПОВЕРХНЯ › ЗМІНИТИ |
| Серединна поверхня (**Midsurface**) | `surface.midsurface` | ПОВЕРХНЯ › СТВОРИТИ |
| Аналіз серединної поверхні (**Midsurface Analysis**) | `surface.midsurface_analyze` | – |
| Морфінг (**Morph**) | `surface.morph` | ПОВЕРХНЯ › ЗМІНИТИ |
| Зміщення поверхні (**Offset Surface**) | `surface.offset` | ПОВЕРХНЯ › СТВОРИТИ |
| Зміщення кривої (**Offset Curve**) | `surface.offset_curve` | ПОВЕРХНЯ › СТВОРИТИ |
| Латка (**Patch**) | `surface.patch` | ПОВЕРХНЯ › СТВОРИТИ |
| Обернути нормаль (**Reverse Normal**) | `surface.reverse_normal` | ПОВЕРХНЯ › ЗМІНИТИ |
| Обертання поверхні (**Surface Revolve**) | `surface.revolve` | ПОВЕРХНЯ › СТВОРИТИ |
| Лінійчата поверхня (**Ruled Surface**) | `surface.ruled` | ПОВЕРХНЯ › СТВОРИТИ |
| Зшити (**Stitch**) | `surface.stitch` | ПОВЕРХНЯ › ЗМІНИТИ |
| Протягування поверхні (**Surface Sweep**) | `surface.sweep` | ПОВЕРХНЯ › СТВОРИТИ |
| Потовщення (**Thicken**) | `surface.thicken` | ПОВЕРХНЯ › СТВОРИТИ |
| Обрізати (**Trim**) | `surface.trim` | ПОВЕРХНЯ › ЗМІНИТИ |
| Розшити (**Unstitch**) | `surface.unstitch` | ПОВЕРХНЯ › ЗМІНИТИ |
| Скасувати обрізання (**Untrim**) | `surface.untrim` | ПОВЕРХНЯ › ЗМІНИТИ |

<a id="construction-geometry"></a>

## Допоміжна геометрія

| Команда | Id | Панель інструментів |
|---|---|---|
| Вісь (**Axis**) | `construct.axis` | ТВЕРДЕ ТІЛО (**SOLID**) › ПОБУДОВА (**CONSTRUCT**) |
| Вісь через ребро (**Axis Through Edge**) | `construct.axis.edge` | ТВЕРДЕ ТІЛО › ПОБУДОВА |
| Вісь, перпендикулярна до грані або площини (**Axis Perpendicular To Face or Plane**) | `construct.axis.normal_to_face` | ТВЕРДЕ ТІЛО › ПОБУДОВА |
| Вісь через циліндр/конус/тор (**Axis Through Cylinder/Cone/Torus**) | `construct.axis.through_cylinder` | ТВЕРДЕ ТІЛО › ПОБУДОВА |
| Вісь через дві площини (**Axis Through Two Planes**) | `construct.axis.two_planes` | ТВЕРДЕ ТІЛО › ПОБУДОВА |
| Вісь через дві точки (**Axis Through Two Points**) | `construct.axis.two_points` | ТВЕРДЕ ТІЛО › ПОБУДОВА |
| Площина (**Plane**) | `construct.plane` | ТВЕРДЕ ТІЛО › ПОБУДОВА |
| Площина вздовж траєкторії (**Plane Along Path**) | `construct.plane.along_path` | ТВЕРДЕ ТІЛО › ПОБУДОВА |
| Площина під кутом (**Plane at Angle**) | `construct.plane.at_angle` | ТВЕРДЕ ТІЛО › ПОБУДОВА |
| Площина через вісь і точку (**Plane Through Axis And Point**) | `construct.plane.axis_point` | ТВЕРДЕ ТІЛО › ПОБУДОВА |
| Серединна площина (**Midplane**) | `construct.plane.midplane` | ТВЕРДЕ ТІЛО › ПОБУДОВА |
| Зміщена площина (**Offset Plane**) | `construct.plane.offset` | ТВЕРДЕ ТІЛО › ПОБУДОВА |
| Перпендикулярна площина (**Perpendicular Plane**) | `construct.plane.perpendicular` | ТВЕРДЕ ТІЛО › ПОБУДОВА |
| Площина через точку, перпендикулярно до лінії (**Plane Through Point, Square To Line**) | `construct.plane.square_to_line` | ТВЕРДЕ ТІЛО › ПОБУДОВА |
| Дотична площина (**Tangent Plane**) | `construct.plane.tangent` | ТВЕРДЕ ТІЛО › ПОБУДОВА |
| Площина через три точки (**Plane Through Three Points**) | `construct.plane.three_points` | ТВЕРДЕ ТІЛО › ПОБУДОВА |
| Площина через два ребра (**Plane Through Two Edges**) | `construct.plane.two_edges` | ТВЕРДЕ ТІЛО › ПОБУДОВА |
| Точка (**Point**) | `construct.point` | ТВЕРДЕ ТІЛО › ПОБУДОВА |
| Точка вздовж траєкторії (**Point Along Path**) | `construct.point.along_path` | ТВЕРДЕ ТІЛО › ПОБУДОВА |
| Точка в усередненому центрі точок (**Point at Average of Points**) | `construct.point.average` | ТВЕРДЕ ТІЛО › ПОБУДОВА |
| Точка в центрі кола/сфери/тора (**Point At Center Of Circle/Sphere/Torus**) | `construct.point.center` | ТВЕРДЕ ТІЛО › ПОБУДОВА |
| Точка на ребрі та площині (**Point At Edge And Plane**) | `construct.point.edge_plane` | ТВЕРДЕ ТІЛО › ПОБУДОВА |
| Точка через три площини (**Point Through Three Planes**) | `construct.point.three_planes` | ТВЕРДЕ ТІЛО › ПОБУДОВА |
| Точка через два ребра (**Point Through Two Edges**) | `construct.point.two_edges` | ТВЕРДЕ ТІЛО › ПОБУДОВА |
| Точка у вершині (**Point At Vertex**) | `construct.point.vertex` | ТВЕРДЕ ТІЛО › ПОБУДОВА |

<a id="sheet-metal"></a>

## Листовий метал

| Команда | Id | Панель інструментів |
|---|---|---|
| Зиг (**Bead**) | `sheet.bead` | – |
| Перетворити на листовий метал (**Convert to Sheet Metal**) | `sheet.convert` | ЛИСТОВИЙ МЕТАЛ (**SHEET METAL**) › СТВОРИТИ (**CREATE**) |
| Кутове з'єднання (**Corner Join**) | `sheet.corner_join` | ЛИСТОВИЙ МЕТАЛ › ЗМІНИТИ (**MODIFY**) |
| Експорт таблиці згинів (**Export Bend Table**) | `sheet.export_bend_table` | – |
| Експорт розгортки у DXF (**Export Flat Pattern as DXF**) | `sheet.export_dxf` | – |
| Відбортовка (**Flange**) | `sheet.flange` | ЛИСТОВИЙ МЕТАЛ › СТВОРИТИ |
| Створити розгортку (**Create Flat Pattern**) | `sheet.flat_pattern` | ЛИСТОВИЙ МЕТАЛ › СТВОРИТИ |
| Згин (**Fold**) | `sheet.fold` | ЛИСТОВИЙ МЕТАЛ › СТВОРИТИ |
| Запресовуване кріплення (**Press-in Hardware**) | `sheet.hardware` | ЛИСТОВИЙ МЕТАЛ › СТВОРИТИ |
| Підгин (**Hem**) | `sheet.hem` | ЛИСТОВИЙ МЕТАЛ › СТВОРИТИ |
| Правила для листового металу (**Sheet Metal Rules**) | `sheet.manage_rules` | ЛИСТОВИЙ МЕТАЛ › ЗМІНИТИ |
| Виміряти тіло з листового металу (**Measure Sheet Metal Body**) | `sheet.measure_body` | – |
| Відбортовка за траєкторією (**Path Flange**) | `sheet.path_flange` | ЛИСТОВИЙ МЕТАЛ › СТВОРИТИ |
| Перфорація (**Perforate**) | `sheet.perforate` | ЛИСТОВИЙ МЕТАЛ › СТВОРИТИ |
| Розпізнати листовий метал (**Recognize Sheet Metal**) | `sheet.recognize` | ЛИСТОВИЙ МЕТАЛ › СТВОРИТИ |
| Зігнути назад (**Refold**) | `sheet.refold` | ЛИСТОВИЙ МЕТАЛ › ЗМІНИТИ |
| Стандартна бібліотека листового металу (**Sheet Metal Standard Library**) | `sheet.rule_library` | – |
| Список правил для листового металу (**List Sheet Metal Rules**) | `sheet.rules` | – |
| Вушко (**Tab**) | `sheet.tab` | ЛИСТОВИЙ МЕТАЛ › СТВОРИТИ |
| Розігнути (**Unfold**) | `sheet.unfold` | ЛИСТОВИЙ МЕТАЛ › ЗМІНИТИ |

<a id="plastic-parts"></a>

## Пластикові деталі

| Команда | Id | Панель інструментів |
|---|---|---|
| Призначити правило для пластику (**Assign Plastic Rule**) | `plastic.assign_rule` | ПЛАСТИК (**PLASTIC**) › НАЛАШТУВАННЯ (**SETUP**) |
| Бобишка (**Boss**) | `plastic.boss` | ПЛАСТИК › СТВОРИТИ (**CREATE**) |
| Буртик (**Lip**) | `plastic.lip` | ПЛАСТИК › СТВОРИТИ |
| Керування правилами для пластику (**Manage Plastic Rules**) | `plastic.manage_rules` | ПЛАСТИК › НАЛАШТУВАННЯ |
| Опора (**Rest**) | `plastic.rest` | ПЛАСТИК › СТВОРИТИ |
| Список правил для пластику (**List Plastic Rules**) | `plastic.rules` | – |
| Защіпка (**Snap Fit**) | `plastic.snap_fit` | ПЛАСТИК › СТВОРИТИ |

<a id="components"></a>

## Компоненти

| Команда | Id | Панель інструментів |
|---|---|---|
| Активувати компонент (**Activate Component**) | `component.activate` | – |
| Активувати батьківський елемент (**Activate Parent**) | `component.activate.parent` | – |
| Розірвати зв'язок (**Break Link**) | `component.break_link` | – |
| Зафіксувати позицію (**Capture Position**) | `component.capture_position` | ТВЕРДЕ ТІЛО (**SOLID**) › ПОЗИЦІЯ (**POSITION**) |
| Знайти ідентичні копії (**Find Identical Copies**) | `component.copies` | – |
| Вставити тіла (**Paste Bodies**) | `component.copy_bodies` | – |
| Новий компонент (**New Component**) | `component.create` | ТВЕРДЕ ТІЛО › ЗБІРКА (**ASSEMBLE**) |
| Циклічна зміна кольору компонента (**Cycle Component Color**) | `component.cycle_color` | – |
| Видалити компонент (**Delete Component**) | `component.delete` | – |
| Редагувати на місці (**Edit in Place**) | `component.edit_in_place` | – |
| Витягти у файл (**Extract to File**) | `component.extract` | – |
| Завершити редагування (**Finish Edit**) | `component.finish_edit` | – |
| Створити компоненти з тіл (**Create Components from Bodies**) | `component.from_bodies` | – |
| Приховати історію компонента (**Hide Component History**) | `component.hide_history` | – |
| Вставити проєкт (**Insert Design**) | `component.insert_design` | ТВЕРДЕ ТІЛО › ЗБІРКА |
| Список зв'язків (**List Links**) | `component.links` | – |
| Список компонентів (**List Components**) | `component.list` | – |
| Властивості деталі (**Part Properties**) | `component.metadata` | – |
| Змінити властивості деталі (**Change Part Properties**) | `component.metadata.set` | – |
| Перемістити тіла в компонент (**Move Bodies to Component**) | `component.move_bodies` | – |
| Перемістити елементи побудови в компонент (**Move Features to Component**) | `component.move_features` | – |
| Перемістити ескізи в компонент (**Move Sketches to Component**) | `component.move_sketches` | – |
| Перемістити ескізи до їхніх деталей (**Move Sketches to Their Parts**) | `component.move_sketches.to_parts` | – |
| Вставити з іншого проєкту (**Paste from Another Design**) | `component.paste_from_design` | – |
| Вставити як новий (**Paste New**) | `component.paste_new` | – |
| Перевизначення маси (**Mass Override**) | `component.physical_override` | – |
| Фізичні властивості компонента (**Component Physical Properties**) | `component.properties` | – |
| Переприв'язати джерело (**Relink Source**) | `component.relink` | – |
| Перейменувати компонент (**Rename Component**) | `component.rename` | – |
| Замінити на зв'язок (**Replace with Link**) | `component.replace_with_link` | – |
| Повернути позицію (**Revert Position**) | `component.revert_position` | ТВЕРДЕ ТІЛО › ПОЗИЦІЯ |
| Показати історію компонента (**Show Component History**) | `component.show_history` | – |
| Розблокувати вміст (**Unlock Contents**) | `component.unlock` | – |
| Оновити зв'язки (**Update Links**) | `component.update_links` | – |

<a id="assembly-joints"></a>

## З'єднання збірки

| Команда | Id | Панель інструментів |
|---|---|---|
| З'єднання за місцем (**As-Built Joint**) | `joint.as_built` | Тверде тіло (**SOLID**) › Зібрати (**ASSEMBLE**) |
| Кулачок (**Cam**) | `joint.cam` | Тверде тіло › Зібрати |
| З'єднання (**Joint**) (J) | `joint.create` | Тверде тіло › Зібрати |
| Видалити з'єднання (**Delete Joint**) | `joint.delete` | – |
| Керувати з'єднаннями (**Drive Joints**) | `joint.drive` | Тверде тіло › Зібрати |
| Динаміка з'єднань (**Joint Dynamics**) | `joint.dynamics` | – |
| Редагувати з'єднання (**Edit Joint**) | `joint.edit` | – |
| Знайти ліміти з'єднання (**Find Joint Limits**) | `joint.find_limits` | – |
| Зубчаста передача (**Gear**) | `joint.gear` | Тверде тіло › Зібрати |
| Перевірити з'єднання (**Inspect Joint**) | `joint.inspect` | – |
| Ліміти з'єднання (**Joint Limits**) | `joint.limits` | – |
| Список з'єднань (**List Joints**) | `joint.list` | – |
| Зв'язок руху (**Motion Link**) | `joint.motion_link` | Тверде тіло › Зібрати |
| Початок координат з'єднання (**Joint Origin**) | `joint.origin` | Тверде тіло › Створити (**CREATE**) |
| Експортувати початок координат як систему відліку (**Export Origin as Frame**) | `joint.origin_frame` | – |
| Рейкова передача (**Rack and Pinion**) | `joint.rack_pinion` | Тверде тіло › Зібрати |
| Точка досяжності (**Reach Point**) | `joint.reach` | – |
| Жорстка група (**Rigid Group**) | `joint.rigid_group` | Тверде тіло › Зібрати |
| Гвинтова передача (**Screw**) | `joint.screw` | Тверде тіло › Зібрати |
| Вирішити з'єднання (**Solve Joints**) | `joint.solve` | – |
| З'єднання протягуванням (**Sweep Joint**) | `joint.sweep` | – |

<a id="configurations"></a>

## Конфігурації

| Команда | Id | Панель інструментів |
|---|---|---|
| Активувати конфігурацію (**Activate Configuration**) | `config.activate` | – |
| Стовпець конфігурації (**Configuration Column**) | `config.column` | – |
| Налаштувати (**Configure**) | `config.configure` | Тверде тіло (**SOLID**) › Налаштувати (**CONFIGURE**) |
| Попередній перегляд конфігурації (**Preview Configuration**) | `config.preview` | – |
| Рядок конфігурації (**Configuration Row**) | `config.row` | – |
| Правило конфігурації (**Configuration Rule**) | `config.rule` | – |
| Правила конфігурації (**Configuration Rules**) | `config.rules` | – |
| Відобразити таблицю конфігурацій (**Display Configuration Table**) | `config.table` | Тверде тіло › Налаштувати |
| Оновити конфігурацію з проєкту (**Update Configuration from Design**) | `config.update_from_design` | – |

<a id="timeline"></a>

## Стрічка історії

| Команда | Id | Панель інструментів |
|---|---|---|
| Додати записаний елемент (**Add Recorded Feature**) | `timeline.add` | – |
| Обчислити все (**Compute All**) | `timeline.compute_all` | Тверде тіло (**SOLID**) › Змінити (**MODIFY**) |
| Копіювати елементи (**Copy Features**) | `timeline.copy` | – |
| Видалити (**Delete**) (Delete) | `timeline.delete` | Тверде тіло › Змінити |
| Залежності елемента (**Feature Dependents**) | `timeline.dependents` | – |
| Редагувати елемент (**Edit Feature**) | `timeline.edit` | – |
| Експортувати сценарій команди (**Export Command Script**) | `timeline.export_script` | – |
| Нова папка елементів (**New Feature Folder**) | `timeline.group` | – |
| Перевірити елемент (**Inspect Feature**) | `timeline.inspect` | – |
| Перемістити об'єкти стрічки історії (**Move Timeline Items**) | `timeline.move_many` | – |
| Перемістити елементи в папку (**Move Features to Folder**) | `timeline.move_to_group` | – |
| Вставити елементи (**Paste Features**) | `timeline.paste` | – |
| Відтворити історію (**Play History**) | `timeline.play` | Перевірка (**INSPECT**) › Історія (**HISTORY**) |
| Редагувати елемент | `timeline.redefine` | – |
| Перейменувати (**Rename**) | `timeline.rename` | – |
| Перейменувати папку елементів (**Rename Feature Folder**) | `timeline.rename_group` | – |
| Змінити порядок елемента (**Reorder Feature**) | `timeline.reorder` | – |
| Змінити порядок елементів (**Reorder Features**) | `timeline.reorder_many` | – |
| Перемістити маркер історії (**Roll History Marker**) | `timeline.roll_to` | – |
| Перемістити історію в кінець (**Roll History to End**) | `timeline.roll_to_end` | – |
| Перемістити історію на початок (**Roll History to Start**) | `timeline.roll_to_start` | – |
| Перемістити маркер стрічки історії (**Move Timeline Marker**) | `timeline.rollback` | – |
| Крок історії назад (**Step History Back**) | `timeline.step_back` | – |
| Крок історії вперед (**Step History Forward**) | `timeline.step_forward` | – |
| Погасити елемент (**Suppress Feature**) | `timeline.suppress` | – |
| Видалити папки елементів (**Remove Feature Folders**) | `timeline.ungroup` | – |

<a id="inspect"></a>

## Перевірка

| Команда | Id | Панель інструментів |
|---|---|---|
| Аналіз доступності (**Accessibility Analysis**) | `inspect.accessibility` | Ескіз (**SKETCH**) › Перевірка (**INSPECT**) |
| Перегляд аналізу (**View Analysis**) | `inspect.analysis` | – |
| Центр мас (**Center of Mass**) | `inspect.center_of_mass` | Ескіз › Перевірка |
| Класифікувати точки (**Classify Points**) | `inspect.classify_points` | – |
| Зазор (**Clearance**) | `inspect.clearance` | – |
| Кольори компонентів (**Component Colors**) | `inspect.colored_components` | Тверде тіло (**SOLID**) › Перевірка |
| Порівняти тіла (**Compare Bodies**) | `inspect.compare` | – |
| Порівняти зображення (**Compare Picture**) | `inspect.compare_picture` | – |
| Аналіз неперервності (**Continuity Analysis**) | `inspect.continuity` | Поверхня (**SURFACE**) › Перевірка |
| Аналіз гребеня кривини (**Curvature Comb Analysis**) | `inspect.curvature_comb` | Ескіз › Перевірка |
| Аналіз карти кривини (**Curvature Map Analysis**) | `inspect.curvature_map` | Ескіз › Перевірка |
| Аналіз ухилів (**Draft Analysis**) | `inspect.draft` | Ескіз › Перевірка |
| Аналіз карти середовища (**Environment Map Analysis**) | `inspect.environment_map` | Ескіз › Перевірка |
| Знайти групи отворів (**Find Hole Stacks**) | `inspect.hole_stacks` | – |
| Перетин (**Interference**) | `inspect.interference` | Тверде тіло › Перевірка |
| Аналіз ізокривих (**Isocurve Analysis**) | `inspect.isocurve` | Ескіз › Перевірка |
| Виміряти (**Measure**) (I) | `inspect.measure` | Тверде тіло › Перевірка |
| Аналіз мінімального радіуса (**Minimum Radius Analysis**) | `inspect.minimum_radius` | Ескіз › Перевірка |
| Перебір параметрів (**Parameter Sweep**) | `inspect.parameter_sweep` | – |
| Порівняти варіанти параметрів (**Compare Parameter Variants**) | `inspect.parameter_variants` | – |
| Аналіз перерізу (**Section Analysis**) | `inspect.section` | Тверде тіло › Перевірка |
| Видалити збережений аналіз перерізу (**Delete Saved Section Analysis**) | `inspect.section.delete` | – |
| Список збережених аналізів перерізу (**List Saved Section Analyses**) | `inspect.section.list` | – |
| Перейменувати збережений аналіз перерізу (**Rename Saved Section Analysis**) | `inspect.section.rename` | – |
| Зберегти аналіз перерізу (**Save Section Analysis**) | `inspect.section.save` | – |
| Показати збережений аналіз перерізу (**Show Saved Section Analysis**) | `inspect.section.show` | – |
| Силует (**Silhouette**) | `inspect.silhouette` | – |
| Досяжність гнізда (**Socket Reach**) | `inspect.socket_reach` | – |
| Аналіз «Зебра» (**Zebra Analysis**) | `inspect.zebra` | Ескіз › Перевірка |

<a id="files"></a>

## Файли

| Команда | Id | Панель інструментів |
|---|---|---|
| Копіювати файл проєкту (**Copy Design File**) | `file.copy` | – |
| Експорт (**Export**) | `file.export` | – |
| Експорт 3MF (**Export 3MF**) | `file.export_3mf` | – |
| Експорт MJCF (**Export MJCF**) | `file.export_mjcf` | – |
| Експорт OBJ (**Export OBJ**) | `file.export_obj` | – |
| Експорт моделі SDF (**Export SDF Model**) | `file.export_sdf` | – |
| Експорт STEP (**Export STEP**) | `file.export_step` | – |
| Експорт STL (**Export STL**) | `file.export_stl` | – |
| Експорт URDF (**Export URDF**) | `file.export_urdf` | – |
| Експорт URDF з параметрами (**Export URDF with Options**) | `file.export_urdf_options` | – |
| Експортувати поточний вигляд як DXF (**Export Current View as DXF**) | `file.export_view_dxf` | – |
| Файли друкованих плат (**PCB Files**) | `file.gerber_files` | – |
| Ключі підпису (**Signing Keys**) | `file.gpg_keys` | – |
| Імпорт за допомогою плагіна (**Import with Plugin**) | `file.import` | – |
| Очистити повторно використані імпорти (**Clear Reused Imports**) | `file.import_cache_clear` | – |
| Вставити друковану плату (**Insert PCB**) (Gerber) | `file.insert_gerber` | Тверде тіло (**SOLID**) › Вставити (**INSERT**) |
| Вставити сітку (**Insert Mesh**) | `file.insert_mesh` | Тверде тіло › Вставити |
| Вставити STEP (**Insert STEP**) | `file.insert_step` | Тверде тіло › Вставити |
| Перемістити файл проєкту (**Move Design File**) | `file.move` | – |
| Новий проєкт (**New Design**) (Ctrl+N) | `file.new` | – |
| Відкрити за допомогою EasyPrint (**Open with EasyPrint**) | `file.open_in_easyprint` | – |
| Повернутися до збереженого (**Revert to Saved**) | `file.revert_saved` | – |
| Зберегти (**Save**) (Ctrl+S) | `file.save` | – |
| Зберегти як (**Save As**) (Ctrl+Shift+S) | `file.save_as` | – |
| Зберегти як сітку (**Save As Mesh**) | `file.save_mesh` | Вставити › Файли (**FILES**) |
| Надіслати до слайсера (**Send to Slicer**) | `file.send_to_slicer` | Вставити › Файли |
| Встановлені слайсери (**Installed Slicers**) | `file.slicers` | – |
| Перетворити STL на STEP (**Convert STL to STEP**) | `file.stl_to_step` | – |
| Перемістити файл проєкту в кошик (**Move Design File to Trash**) | `file.trash` | – |
| Перевірити підпис (**Verify Signature**) | `file.verify` | – |

<a id="documents"></a>

## Документи

| Команда | Id | Панель інструментів |
|---|---|---|
| Інформація про файл проєкту (**Design File Info**) | `doc.info` | – |
| Відкрити (**Open**) (Ctrl+O) | `doc.open` | – |
| Відновити проєкт (**Recover Design**) | `doc.recover` | – |
| Відхилити відновлений проєкт (**Discard Recovered Design**) | `doc.recovery_discard` | – |
| Проєкти, що підлягають відновленню (**Recoverable Designs**) | `doc.recovery_list` | – |

<a id="edit"></a>

## Редагування

| Команда | Id | Панель інструментів |
|---|---|---|
| Контрольна точка (**Checkpoint**) | `edit.checkpoint` | – |
| Повторити (**Redo**) (Ctrl+Y) | `edit.redo` | – |
| Повторити останню команду (**Repeat Last Command**) (Shift+R) | `edit.repeat` | – |
| Відновити контрольну точку (**Restore Checkpoint**) | `edit.restore_checkpoint` | – |
| Скасувати (**Undo**) (Ctrl+Z) | `edit.undo` | – |

## `appearance.*`

| Команда | Id | Панель інструментів |
|---|---|---|
| Зовнішній вигляд (**Appearance**) (A) | `appearance.assign` | Тверде тіло (**SOLID**) › Змінити (**MODIFY**) |
| Ланцюг зовнішнього вигляду (**Appearance Chain**) | `appearance.chain` | – |
| Копіювати вигляд (**Copy Look**) (Ctrl+Alt+C) | `appearance.copy` | – |
| Улюблений вигляд (**Favorite Look**) | `appearance.favorite` | – |
| Бібліотека зовнішніх виглядів (**Appearance Library**) | `appearance.library` | – |
| Список зовнішніх виглядів (**List Appearances**) | `appearance.list` | – |
| Зафарбувати зовнішнім виглядом (**Paint Appearance**) (B) | `appearance.paint` | – |
| Вставити вигляд (**Paste Look**) (Ctrl+Alt+V) | `appearance.paste` | – |
| Вибрати зовнішній вигляд (**Pick Up Appearance**) (I) | `appearance.pick_up` | – |
| Замінити зовнішній вигляд (**Replace Appearance**) | `appearance.replace` | – |

## `assembly.*`

| Команда | Id | Панель інструментів |
|---|---|---|
| Специфікація (**Bill of Materials**) | `assembly.bom` | Тверде тіло (**SOLID**) › Перевірка (**INSPECT**) |
| Змінити номер позиції (**Change Item Number**) | `assembly.bom.item.set` | – |
| Перенумерувати позиції (**Renumber Items**) | `assembly.bom.renumber` | – |
| Накласти обмеження (**Constrain**) | `assembly.constraint.create` | Тверде тіло › Зібрати (**ASSEMBLE**) |
| Редагувати обмеження (**Edit Constraint**) | `assembly.constraint.edit` | – |
| Масові характеристики (**Mass Properties**) | `assembly.mass_properties` | – |

## `body.*`

| Команда | Id | Панель інструментів |
|---|---|---|
| Форма колізії (**Collision Shape**) | `body.collision` | – |
| Лінії ребер (**Edge Lines**) | `body.edge_lines` | – |
| Друкувати грань (**Print Face**) (Ctrl+B) | `body.print_face` | – |
| Перевірити грані для друку (**Check Print Faces**) | `body.print_faces` | – |
| Видалити історію (**Remove History**) | `body.remove_history` | – |
| Перейменувати тіло (**Rename Body**) | `body.rename` | – |
| Виправити деталь (**Repair Part**) | `body.repair` | – |

## `browser.*`

| Команда | Id | Панель інструментів |
|---|---|---|
| Згорнути все (**Collapse All**) | `browser.collapse_all` | – |
| Розгорнути все (**Expand All**) | `browser.expand_all` | – |
| Пошук у браузері (**Search the Browser**) | `browser.find` | – |
| Нова група (**New Group**) | `browser.group` | – |
| Ізолювати (**Isolate**) (Ctrl+I) | `browser.isolate` | – |
| Перемістити об'єкти браузера (**Move Browser Items**) | `browser.move` | – |
| Непрозорість (**Opacity**) | `browser.opacity` | – |
| Впорядкувати об'єкти браузера (**Order Browser Items**) | `browser.order` | – |
| Перейменувати групу (**Rename Group**) | `browser.rename_group` | – |
| Перемістити в компонент (**Move to Component**) | `browser.reparent` | – |
| Показати/приховати площини (**Show/Hide Planes**) | `browser.toggle_planes` | – |
| Показати/приховати довідкову геометрію (**Show/Hide Reference Geometry**) | `browser.toggle_reference` | – |
| Розгрупувати (**Ungroup**) | `browser.ungroup` | – |
| Вийти з ізоляції (**Exit Isolation**) (Ctrl+Shift+I) | `browser.unisolate` | – |
| Показати/приховати (**Show/Hide**) | `browser.visibility` | – |

## `canvas.*`

| Команда | Id | Панель інструментів |
|---|---|---|
| Калібрувати полотно (Calibrate Canvas) | `canvas.calibrate` | — |
| Декаль (Decal) | `canvas.decal` | ЕСКІЗ (SKETCH) › ВСТАВКА (INSERT) |
| Видалити полотно (Delete Canvas) | `canvas.delete` | — |
| Редагувати полотно (Edit Canvas) | `canvas.edit` | ЕСКІЗ › ВСТАВКА |
| Вписати ескіз (Frame Sketch) | `canvas.frame_sketch` | — |
| Полотно (Canvas) | `canvas.insert` | ЕСКІЗ › ВСТАВКА |
| Вирівняти полотно (Straighten Canvas) | `canvas.straighten` | — |
| Полотно в ескіз (Canvas to Sketch) | `canvas.to_sketch` | — |

## `contact.*`

| Команда | Id | Панель інструментів |
|---|---|---|
| Перевірити контакт (Check Contact) | `contact.check` | — |
| Новий набір контактів (New Contact Set) | `contact.create` | ТВЕРДЕ ТІЛО (SOLID) › ЗБІРКА (ASSEMBLE) |
| Вимкнути контакт (Disable Contact) | `contact.disable_all` | ТВЕРДЕ ТІЛО › ЗБІРКА |
| Редагувати набір контактів (Edit Contact Set) | `contact.edit` | — |
| Увімкнути всі контакти (Enable All Contact) | `contact.enable_all` | ТВЕРДЕ ТІЛО › ЗБІРКА |
| Увімкнути набори контактів (Enable Contact Sets) | `contact.enable_sets` | ТВЕРДЕ ТІЛО › ЗБІРКА |
| Список наборів контактів (List Contact Sets) | `contact.list` | — |

## `diagnostics.*`

| Команда | Id | Панель інструментів |
|---|---|---|
| Звіт про збій (Crash Report) | `diagnostics.crash_report` | — |
| Звіти про збої (Crash Reports) | `diagnostics.crash_reports` | — |
| Видалити звіти про збої (Delete Crash Reports) | `diagnostics.crash_reports.clear` | — |
| Тест на збій (Crash Test) | `diagnostics.crash_test` | — |
| Профіль (Profile) | `diagnostics.profile` | — |
| Повідомити про проблему (Report an Issue) | `diagnostics.report_issue` | — |
| Статус звіту (Report Status) | `diagnostics.report_issue_status` | — |
| Перевірка (Validation) | `diagnostics.validation` | — |

## `document.*`

| Команда | Id | Панель інструментів |
|---|---|---|
| Показати проєкт (Show Design) | `document.activate` | — |
| Закрити проєкт (Close design) | `document.close` | — |
| Дослідити проєкт (Inspect Design) | `document.inspect` | — |
| Список проєктів (List Designs) | `document.list` | — |
| Властивості проєкту (Design Properties) | `document.metadata` | — |
| Видалити властивість проєкту (Remove Design Property) | `document.metadata.remove` | — |
| Змінити властивості проєкту (Change Design Properties) | `document.metadata.set` | — |
| Ревізія проєкту (Design Revision) | `document.revision` | — |
| Змінити одиниці вимірювання проєкту (Change Design Units) | `document.units` | — |

## `drawing.*`

| Команда | Id | Панель інструментів |
|---|---|---|
| Вирівняти анотації (**Align Annotations**) *(заплановано: [#4896](https://github.com/bherbruck/solidcraft/issues/4896))* | `drawing.annotations.align` | КРЕСЛЕННЯ: АНОТАЦІЇ › ВПОРЯДКУВАННЯ (**DRAWING ANNOTATE › ARRANGE**) |
| Розподілити анотації (**Space Annotations**) *(заплановано: [#4896](https://github.com/bherbruck/solidcraft/issues/4896))* | `drawing.annotations.space` | КРЕСЛЕННЯ: АНОТАЦІЇ › ВПОРЯДКУВАННЯ |
| Виключити автоматичний маркер центру (**Exclude Automatic Center Mark**) | `drawing.auto_center_mark.exclude` | – |
| Включити автоматичний маркер центру (**Include Automatic Center Mark**) | `drawing.auto_center_mark.include` | – |
| Перевірити автоматичні маркери центру (**Inspect Automatic Center Marks**) | `drawing.auto_center_mark.inspect` | – |
| Налаштувати автоматичні маркери центру (**Set Automatic Center Marks**) | `drawing.auto_center_mark.set` | – |
| Виноска (**Balloon**) *(заплановано: [#3874](https://github.com/bherbruck/solidcraft/issues/3874))* | `drawing.balloon` | КРЕСЛЕННЯ: ДЕТАЛІ › ЗБІРКА (**DRAWING PARTS › ASSEMBLY**) |
| Додати виноску (**Add Balloon**) | `drawing.balloon.add` | – |
| Автоматична виноска (**Auto Balloon**) *(заплановано: [#13067](https://github.com/bherbruck/solidcraft/issues/13067))* | `drawing.balloon.auto` | КРЕСЛЕННЯ: ДЕТАЛІ › ЗБІРКА |
| Видалити виноску (**Delete Balloon**) | `drawing.balloon.delete` | – |
| Редагувати виноску (**Edit Balloon**) | `drawing.balloon.edit` | – |
| Перевірити виноску (**Inspect Balloon**) | `drawing.balloon.inspect` | – |
| Відновити виноску (**Repair Balloon**) | `drawing.balloon.repair` | – |
| Попередній перегляд розривів вигляду (**Preview View Breaks**) | `drawing.break.preview` | – |
| Додати осьову лінію (**Add Center Line**) | `drawing.center_line.add` | – |
| Редагувати осьову лінію (**Edit Center Line**) | `drawing.center_line.edit` | – |
| Перевірити осьову лінію (**Inspect Center Line**) | `drawing.center_line.inspect` | – |
| Видалити осьову лінію (**Remove Center Line**) | `drawing.center_line.remove` | – |
| Додати маркер центру (**Add Center Mark**) | `drawing.center_mark.add` | – |
| Редагувати маркер центру (**Edit Center Mark**) | `drawing.center_mark.edit` | – |
| Перевірити маркер центру (**Inspect Center Mark**) | `drawing.center_mark.inspect` | – |
| Видалити маркер центру (**Remove Center Mark**) | `drawing.center_mark.remove` | – |
| Маркер центру (**Center Mark**) *(заплановано: [#4896](https://github.com/bherbruck/solidcraft/issues/4896))* | `drawing.centre_mark` | КРЕСЛЕННЯ: АНОТАЦІЇ › СИМВОЛИ (**DRAWING ANNOTATE › SYMBOLS**) |
| Перевірити креслення (**Check Drawing**) | `drawing.check` | – |
| Перевірити креслення *(заплановано: [#4894](https://github.com/bherbruck/solidcraft/issues/4894))* | `drawing.check.planned` | КРЕСЛЕННЯ: РЕЦЕНЗУВАННЯ › ЗМІНИ (**DRAWING REVIEW › CHANGES**) |
| Закрити креслення (**Close Drawing**) | `drawing.close` | – |
| Створити креслення (**Create Drawing**) | `drawing.create` | – |
| База (**Datum**) *(заплановано: [#4896](https://github.com/bherbruck/solidcraft/issues/4896))* | `drawing.datum` | – |
| Видалити креслення (**Delete Drawing**) | `drawing.delete` | – |
| Розмір на кресленні (**Drawing Dimension**) *(заплановано: [#4896](https://github.com/bherbruck/solidcraft/issues/4896))* | `drawing.dimension` | КРЕСЛЕННЯ: АНОТАЦІЇ › ВИМІРЮВАННЯ (**DRAWING ANNOTATE › MEASURE**) |
| Додати розмір на креслення (**Add Drawing Dimension**) | `drawing.dimension.add` | – |
| Ланцюг (**Chain**) *(заплановано: [#4896](https://github.com/bherbruck/solidcraft/issues/4896))* | `drawing.dimension.chain` | КРЕСЛЕННЯ: АНОТАЦІЇ › ВИМІРЮВАННЯ |
| Редагувати розмір на кресленні (**Edit Drawing Dimension**) | `drawing.dimension.edit` | – |
| Розміри моделі (**Model Dimensions**) | `drawing.dimension.from_model` | – |
| Розміри моделі *(заплановано: [#13054](https://github.com/bherbruck/solidcraft/issues/13054))* | `drawing.dimension.from_model.planned` | КРЕСЛЕННЯ: АНОТАЦІЇ › ВИМІРЮВАННЯ |
| Перевірити розмір на кресленні (**Inspect Drawing Dimension**) | `drawing.dimension.inspect` | – |
| Відновити розмір на кресленні (**Repair Drawing Dimension**) | `drawing.dimension.repair` | – |
| Запропонувати (**Suggest**) *(заплановано: [#4896](https://github.com/bherbruck/solidcraft/issues/4896))* | `drawing.dimension.suggest` | КРЕСЛЕННЯ: АНОТАЦІЇ › ВИМІРЮВАННЯ |
| Впорядкувати (**Tidy**) *(заплановано: [#4896](https://github.com/bherbruck/solidcraft/issues/4896))* | `drawing.dimension.tidy` | КРЕСЛЕННЯ: АНОТАЦІЇ › ВПОРЯДКУВАННЯ |
| Експортувати аркуш (**Export Sheet**) | `drawing.export` | КРЕСЛЕННЯ: РЕЦЕНЗУВАННЯ › ВИВІД (**DRAWING REVIEW › OUTPUT**) |
| Видалити заливку аркуша (**Delete Sheet Fill**) | `drawing.fill.delete` | – |
| Редагувати заливку аркуша (**Edit Sheet Fill**) | `drawing.fill.edit` | – |
| Перевірити заливку аркуша (**Inspect Sheet Fill**) | `drawing.fill.inspect` | – |
| Список профілів заливки (**List Fill Profiles**) | `drawing.fill.profiles` | – |
| Допуски форми та розташування (**GD&T**) *(заплановано: [#7257](https://github.com/bherbruck/solidcraft/issues/7257))* | `drawing.gdt` | КРЕСЛЕННЯ: АНОТАЦІЇ › СИМВОЛИ |
| Штрихування (**Hatch**) *(заплановано: [#7062](https://github.com/bherbruck/solidcraft/issues/7062))* | `drawing.hatch` | КРЕСЛЕННЯ: КОМПОНУВАННЯ › ВСТАВКА (**DRAWING LAYOUT › INSERT**) |
| Виноска отвору (**Hole Callout**) | `drawing.hole_callout` | – |
| Виноска отвору *(заплановано: [#4896](https://github.com/bherbruck/solidcraft/issues/4896))* | `drawing.hole_callout.planned` | КРЕСЛЕННЯ: АНОТАЦІЇ › ВИМІРЮВАННЯ |
| Вставити зображення (**Insert Image**) *(заплановано: [#4894](https://github.com/bherbruck/solidcraft/issues/4894))* | `drawing.image` | КРЕСЛЕННЯ: КОМПОНУВАННЯ › ВСТАВКА |
| Додати зображення (**Add Image**) | `drawing.image.add` | – |
| Перевірити креслення (**Inspect Drawing**) | `drawing.inspect` | – |
| Примітка з виноскою (**Leader Note**) *(заплановано: [#4896](https://github.com/bherbruck/solidcraft/issues/4896))* | `drawing.leader` | КРЕСЛЕННЯ: АНОТАЦІЇ › ПРИМІТКИ (**DRAWING ANNOTATE › NOTES**) |
| Лінія на кресленні (**Drawing Line**) *(заплановано: [#4890](https://github.com/bherbruck/solidcraft/issues/4890))* | `drawing.line` | – |
| Список креслень (**List Drawings**) | `drawing.list` | – |
| Примітка на кресленні (**Drawing Note**) *(заплановано: [#4896](https://github.com/bherbruck/solidcraft/issues/4896))* | `drawing.note` | КРЕСЛЕННЯ: АНОТАЦІЇ › ПРИМІТКИ |
| Додати примітку (**Add Note**) | `drawing.note.add` | – |
| Примітка фаски (**Chamfer Note**) *(заплановано: [#13028](https://github.com/bherbruck/solidcraft/issues/13028))* | `drawing.note.chamfer` | КРЕСЛЕННЯ: АНОТАЦІЇ › ПРИМІТКИ |
| Видалити примітку (**Delete Note**) | `drawing.note.delete` | – |
| Редагувати примітку (**Edit Note**) | `drawing.note.edit` | – |
| Перевірити примітку (**Inspect Note**) | `drawing.note.inspect` | – |
| Відкрити креслення (**Open Drawing**) | `drawing.open` | – |
| Специфікація (**Parts List**) *(заплановано: [#3874](https://github.com/bherbruck/solidcraft/issues/3874))* | `drawing.parts_list` | КРЕСЛЕННЯ: ДЕТАЛІ › ЗБІРКА |
| Перенумерувати (**Renumber**) *(заплановано: [#3874](https://github.com/bherbruck/solidcraft/issues/3874))* | `drawing.parts_list.renumber` | КРЕСЛЕННЯ: ДЕТАЛІ › ЗБІРКА |
| Видалити масив заливки (**Delete Fill Pattern**) | `drawing.pattern.delete` | – |
| Імпортувати масив заливки (**Import Fill Pattern**) | `drawing.pattern.import` | – |
| Перевірити масив заливки (**Inspect Fill Pattern**) | `drawing.pattern.inspect` | – |
| Друк креслення (**Print Drawing**) (Ctrl+P) | `drawing.print` | КРЕСЛЕННЯ: РЕЦЕНЗУВАННЯ › ВИВІД |
| Властивості креслення (**Drawing Properties**) | `drawing.properties` | – |
| Видалити властивість креслення (**Remove Drawing Property**) | `drawing.properties.remove` | – |
| Змінити властивості креслення (**Change Drawing Properties**) | `drawing.properties.set` | – |
| Замінити модель (**Replace Model**) *(заплановано: [#13029](https://github.com/bherbruck/solidcraft/issues/13029))* | `drawing.replace_model` | КРЕСЛЕННЯ: РЕЦЕНЗУВАННЯ › ЗМІНИ |
| Перегляд ресурсів креслення (**Browse Drawing Resources**) *(заплановано: [#4894](https://github.com/bherbruck/solidcraft/issues/4894))* | `drawing.resources` | – |
| Випустити ревізію (**Issue Revision**) | `drawing.revise` | – |
| Випустити ревізію *(заплановано: [#3874](https://github.com/bherbruck/solidcraft/issues/3874))* | `drawing.revise.planned` | КРЕСЛЕННЯ: РЕЦЕНЗУВАННЯ › РЕВІЗІЇ (**DRAWING REVIEW › REVISION**) |
| Додати ревізію креслення (**Add Drawing Revision**) *(заплановано: [#4894](https://github.com/bherbruck/solidcraft/issues/4894))* | `drawing.revision` | КРЕСЛЕННЯ: РЕЦЕНЗУВАННЯ › РЕВІЗІЇ |
| Додати ревізію (**Add Revision**) | `drawing.revision.add` | – |
| Видалити ревізію (**Delete Revision**) | `drawing.revision.delete` | – |
| Редагувати ревізію (**Edit Revision**) | `drawing.revision.edit` | – |
| Додати тег ревізії (**Add Revision Tag**) | `drawing.revision.tag.add` | – |
| Тег ревізії (**Revision Tag**) *(заплановано: [#3874](https://github.com/bherbruck/solidcraft/issues/3874))* | `drawing.revision.tag.add.planned` | КРЕСЛЕННЯ: РЕЦЕНЗУВАННЯ › РЕВІЗІЇ |
| Видалити тег ревізії (**Delete Revision Tag**) | `drawing.revision.tag.delete` | – |
| Редагувати тег ревізії (**Edit Revision Tag**) | `drawing.revision.tag.edit` | – |
| Таблиця ревізій (**Revision Table**) *(заплановано: [#4894](https://github.com/bherbruck/solidcraft/issues/4894))* | `drawing.revision_table` | КРЕСЛЕННЯ: ДЕТАЛІ › ТАБЛИЦІ (**DRAWING PARTS › TABLES**) |
| Накреслити аркуш (**Draw Sheet**) | `drawing.scene` | – |
| Що знаходиться під точкою (**What Is Under a Point**) | `drawing.scene.hit` | – |
| Лінія під точкою (**Line Under a Point**) | `drawing.scene.line` | – |
| Налаштування креслення (**Drawing Settings**) | `drawing.set` | – |
| Додати аркуш (**Add Sheet**) | `drawing.sheet.add` | – |
| Видалити аркуш (**Delete Sheet**) | `drawing.sheet.delete` | – |
| Змінити порядок аркушів (**Reorder Sheets**) | `drawing.sheet.reorder` | – |
| Налаштування аркуша (**Sheet Settings**) | `drawing.sheet.set` | – |
| Ескіз аркуша (**Sheet Sketch**) *(заплановано: [#5425](https://github.com/bherbruck/solidcraft/issues/5425))* | `drawing.sheet_sketch` | КРЕСЛЕННЯ: КОМПОНУВАННЯ › ВСТАВКА |
| Створити ескіз аркуша (**Create Sheet Sketch**) | `drawing.sketch.create` | – |
| Редагувати ескіз аркуша (**Edit Sheet Sketch**) | `drawing.sketch.edit` | – |
| Залити ескіз аркуша (**Fill Sheet Sketch**) | `drawing.sketch.fill` | – |
| Перевірити ескіз аркуша (**Inspect Sheet Sketch**) | `drawing.sketch.inspect` | – |
| Статус креслення (**Drawing Status**) | `drawing.status` | – |
| Текстура поверхні (**Surface Texture**) *(заплановано: [#7258](https://github.com/bherbruck/solidcraft/issues/7258))* | `drawing.surface_texture` | КРЕСЛЕННЯ: АНОТАЦІЇ › СИМВОЛИ |
| Визначити символ (**Define Symbol**) | `drawing.symbol.define` | – |
| Видалити символ (**Delete Symbol**) | `drawing.symbol.delete` | – |
| Редагувати символ (**Edit Symbol**) | `drawing.symbol.edit` | – |
| Додати таблицю (**Add Table**) | `drawing.table.add` | – |
| Видалити таблицю (**Delete Table**) | `drawing.table.delete` | – |
| Редагувати таблицю (**Edit Table**) | `drawing.table.edit` | – |
| Редагувати таблицю *(заплановано: [#3874](https://github.com/bherbruck/solidcraft/issues/3874))* | `drawing.table.edit.planned` | КРЕСЛЕННЯ: ДЕТАЛІ › ТАБЛИЦІ |
| Перевірити таблицю (**Inspect Table**) | `drawing.table.inspect` | – |
| Застосувати шаблон креслення (**Apply Drawing Template**) | `drawing.template.apply` | – |
| Список шаблонів креслення (**List Drawing Templates**) | `drawing.template.list` | – |
| Зберегти як шаблон креслення (**Save as Drawing Template**) | `drawing.template.save` | – |
| Логотип основного напису (**Title Block Logo**) | `drawing.title_block.logo` | – |
| Оновити креслення (**Update Drawing**) | `drawing.update` | – |
| Оновити креслення *(заплановано: [#4892](https://github.com/bherbruck/solidcraft/issues/4892))* | `drawing.update.planned` | КРЕСЛЕННЯ: РЕЦЕНЗУВАННЯ › ЗМІНИ |
| Допоміжний вигляд (**Auxiliary View**) | `drawing.view.auxiliary` | – |
| Допоміжний вигляд *(заплановано: [#13044](https://github.com/bherbruck/solidcraft/issues/13044))* | `drawing.view.auxiliary.planned` | КРЕСЛЕННЯ: КОМПОНУВАННЯ › ВИГЛЯДИ (**DRAWING LAYOUT › VIEWS**) |
| Базовий вигляд (**Base View**) | `drawing.view.base` | – |
| Базовий вигляд *(заплановано: [#4816](https://github.com/bherbruck/solidcraft/issues/4816))* | `drawing.view.base.planned` | КРЕСЛЕННЯ: КОМПОНУВАННЯ › ВИГЛЯДИ |
| Вигляд з розривом (**Break View**) *(заплановано: [#7578](https://github.com/bherbruck/solidcraft/issues/7578))* | `drawing.view.break` | КРЕСЛЕННЯ: КОМПОНУВАННЯ › ВИГЛЯДИ |
| Копіювати вигляд на аркуш (**Copy View to Sheet**) | `drawing.view.copy_to_sheet` | – |
| Копіювати на аркуш (**Copy to sheet**) *(заплановано: [#4894](https://github.com/bherbruck/solidcraft/issues/4894))* | `drawing.view.copy_to_sheet.planned` | КРЕСЛЕННЯ: КОМПОНУВАННЯ › ВПОРЯДКУВАННЯ (**DRAWING LAYOUT › ARRANGE**) |
| Виносний елемент (**Detail View**) | `drawing.view.detail` | – |
| Виносний елемент *(заплановано: [#4816](https://github.com/bherbruck/solidcraft/issues/4816))* | `drawing.view.detail.planned` | КРЕСЛЕННЯ: КОМПОНУВАННЯ › ВИГЛЯДИ |
| Чорновий вигляд (**Draft View**) *(заплановано: [#4894](https://github.com/bherbruck/solidcraft/issues/4894))* | `drawing.view.draft` | КРЕСЛЕННЯ: КОМПОНУВАННЯ › ВИГЛЯДИ |
| Редагувати вигляд креслення (**Edit Drawing View**) | `drawing.view.edit` | – |
| Вигляд розгортки (**Flat Pattern View**) | `drawing.view.flat` | – |
| Вигляд розгортки *(заплановано: [#13030](https://github.com/bherbruck/solidcraft/issues/13030))* | `drawing.view.flat_pattern` | КРЕСЛЕННЯ: КОМПОНУВАННЯ › ВИГЛЯДИ |
| Перевірити вигляд креслення (**Inspect Drawing View**) | `drawing.view.inspect` | – |
| Перемістити вигляд (**Move View**) | `drawing.view.move` | – |
| Перемістити вигляд на аркуш (**Move View to Sheet**) | `drawing.view.move_to_sheet` | – |
| Перемістити на аркуш (**Move to sheet**) *(заплановано: [#4894](https://github.com/bherbruck/solidcraft/issues/4894))* | `drawing.view.move_to_sheet.planned` | КРЕСЛЕННЯ: КОМПОНУВАННЯ › ВПОРЯДКУВАННЯ |
| Наочний вигляд (**Pictorial View**) *(заплановано: [#13044](https://github.com/bherbruck/solidcraft/issues/13044))* | `drawing.view.pictorial` | КРЕСЛЕННЯ: КОМПОНУВАННЯ › ВИГЛЯДИ |
| Проєкційний вигляд (**Projected View**) | `drawing.view.projected` | – |
| Проєкційний вигляд *(заплановано: [#4816](https://github.com/bherbruck/solidcraft/issues/4816))* | `drawing.view.projected.planned` | – |
| Проєкційний вигляд у точці (**Projected View at Point**) | `drawing.view.projection_for` | – |
| Переріз (**Section View**) | `drawing.view.section` | – |
| Переріз *(заплановано: [#4816](https://github.com/bherbruck/solidcraft/issues/4816))* | `drawing.view.section.planned` | КРЕСЛЕННЯ: КОМПОНУВАННЯ › ВИГЛЯДИ |
| Знімок вигляду креслення (**Drawing View Snapshot**) | `drawing.view.snapshot` | – |
| Стандартні вигляди (**Standard Views**) | `drawing.view.standard` | – |
| Вирівняти вигляди (**Align Views**) *(заплановано: [#4894](https://github.com/bherbruck/solidcraft/issues/4894))* | `drawing.views.align` | КРЕСЛЕННЯ: КОМПОНУВАННЯ › ВПОРЯДКУВАННЯ |
| Зварювання (**Weld**) *(заплановано: [#7259](https://github.com/bherbruck/solidcraft/issues/7259))* | `drawing.weld` | КРЕСЛЕННЯ: АНОТАЦІЇ › СИМВОЛИ |

## `engine.*`

| Команда | Id | Панель інструментів |
|---|---|---|
| Список команд (**List Commands**) | `engine.commands` | – |
| Опис команди (**Describe Command**) | `engine.describe` | – |

## `explode.*`

| Команда | Id | Панель інструментів |
|---|---|---|
| Рознесений вигляд (**Exploded View**) | `explode.create` | ТВЕРДЕ ТІЛО › ЗБІРКА (**SOLID › ASSEMBLE**) |
| Видалити рознесений вигляд (**Delete Exploded View**) | `explode.delete` | – |
| Список рознесених виглядів (**List Exploded Views**) | `explode.list` | – |
| Показати рознесений вигляд (**Show Exploded View**) | `explode.show` | – |

## `expr.*`

| Команда | Id | Панель інструментів |
|---|---|---|
| Обчислити вираз (**Evaluate Expression**) | `expr.evaluate` | – |

## `face.*`

| Команда | Id | Панель інструментів |
|---|---|---|
| Видалити грань (**Delete Face**) | `face.delete` | ТВЕРДЕ ТІЛО › ЗМІНИТИ (**SOLID › MODIFY**) |

## `form.*`

| Команда | Id | Панель інструментів |
|---|---|---|
| Експорт форм Blender (**Export Blender Forms**) | `form.blend.export` | ПОВЕРХНЯ › ФОРМИ (**SURFACE › FORMS**) |
| Імпорт форм Blender (**Import Blender Forms**) | `form.blend.import` | ПОВЕРХНЯ › ФОРМИ |
| Редагувати форму (**Edit Form**) | `form.edit` | – |
| Труба форми (**Form Pipe**) | `form.pipe` | ПОВЕРХНЯ › ФОРМИ |
| Скасувати форму (**Cancel Form**) | `form.prototype.close` | – |
| Завершити форму (**Finish Form**) | `form.prototype.commit` | – |
| Створити форму (**Create Form**) | `form.prototype.create` | ПОВЕРХНЯ › ФОРМИ |
| Видавлювання форми перетягуванням (**Extrude Form by Dragging**) | `form.prototype.extrude_drag` | – |
| Параметри завершення форми (**Form Finish Options**) | `form.prototype.finish_options` | – |
| Вставити ребро форми (**Insert Form Edge**) | `form.prototype.insert_edge` | – |
| Вставити цикл ребер форми (**Insert Form Edge Loop**) | `form.prototype.insert_loop` | – |
| Вставити точки форми (**Insert Form Points**) | `form.prototype.insert_points` | – |
| Перевірити форму (**Inspect Form**) | `form.prototype.inspect` | – |
| Узгодити межу форми (**Match Form Boundary**) | `form.prototype.match` | – |
| Параметри форми (**Form Parameters**) | `form.prototype.parameters` | – |
| Випрямити або згладити форму (**Straighten or Flatten Form**) | `form.prototype.project` | – |
| Якість попереднього перегляду форми (**Form Preview Quality**) | `form.prototype.quality` | – |
| Повторити редагування форми (**Redo Form Edit**) | `form.prototype.redo` | – |
| Уточнити грані форми (**Refine Form Faces**) | `form.prototype.refine` | – |
| Витягнути поверхню форми (**Pull Form Surface**) | `form.prototype.set_surface_vertices` | – |
| Витягнути вершини форми (**Pull Form Vertices**) | `form.prototype.set_vertices` | – |
| Симетрія форми (**Form Symmetry**) | `form.prototype.symmetry` | – |
| Застосувати інструмент форми (**Apply Form Tool**) | `form.prototype.tool.apply` | – |
| Попередній перегляд інструмента форми (**Preview Form Tool**) | `form.prototype.tool.begin` | – |
| Скасувати інструмент форми (**Cancel Form Tool**) | `form.prototype.tool.cancel` | – |
| Оновити попередній перегляд інструмента форми (**Update Form Tool Preview**) | `form.prototype.tool.preview` | – |
| Редагувати топологію форми (**Edit Form Topology**) | `form.prototype.topology` | – |
| Розмістити форму (**Place Form**) | `form.prototype.transform` | – |
| Скасувати редагування форми (**Undo Form Edit**) | `form.prototype.undo` | – |
| Роз'єднати форму (**Unweld Form**) | `form.prototype.unweld` | – |
| Перевірити CAD форми (**Check Form CAD**) | `form.prototype.validate` | – |
| З'єднати форми (**Weld Forms**) | `form.prototype.weld` | – |
| З'єднати уточнені форми (**Weld Refined Forms**) | `form.refined_weld` | – |
| Видалити з'єднання уточненої форми (**Remove Refined Form Weld**) | `form.refined_weld.remove` | – |
| Відновити підтримку форми (**Repair Form Support**) | `form.repair` | – |
| Поверхня форми (**Form Surface**) | `form.surface` | ПОВЕРХНЯ › ФОРМИ |

## `frame.*`

| Команда | Id | Панель інструментів |
|---|---|---|
| Підрізати круглу трубу (**Cope Round Tube**) | `frame.cope` | – |
| Торцева заглушка (**End Cap**) | `frame.end_cap` | ЗВАРНІ КОНСТРУКЦІЇ › СТВОРИТИ (**WELDMENTS › CREATE**) |
| Експорт шаблону підрізування як DXF (**Export Cope Template as DXF**) | `frame.export_cope_dxf` | – |
| Косинка (**Gusset**) | `frame.gusset` | ЗВАРНІ КОНСТРУКЦІЇ › СТВОРИТИ |
| Елемент рами (**Frame Member**) | `frame.member` | ЗВАРНІ КОНСТРУКЦІЇ › СТВОРИТИ |
| Багатоконтурне обрізання кута (**Multi-Trim Corner**) | `frame.multi_trim` | – |
| Монтажна пластина (**Mounting Plate**) | `frame.plate` | ЗВАРНІ КОНСТРУКЦІЇ › СТВОРИТИ |
| Вставити профіль (**Insert Profile**) | `frame.profile.insert` | – |
| Бібліотека профілів (**Profile Library**) | `frame.profile.list` | – |
| Властивості профілю (**Profile Properties**) | `frame.profile.properties` | – |
| Видалити трубу (**Remove Tube**) | `frame.remove_member` | – |
| Обертати елемент (**Rotate Member**) | `frame.rotate_member` | ЗВАРНІ КОНСТРУКЦІЇ › ЗМІНИТИ (**WELDMENTS › MODIFY**) |
| Обрізати/Подовжити (**Trim/Extend**) | `frame.trim` | ЗВАРНІ КОНСТРУКЦІЇ › ЗМІНИТИ |

## `layout.*`

| Команда | Id | Панель інструментів |
|---|---|---|
| Застосувати макет (**Apply Layout**) | `layout.apply` | – |
| Видалити макет (**Delete Layout**) | `layout.delete` | – |
| Перевірити макет (**Inspect Layout**) | `layout.get` | – |
| Скинути макет (**Reset Layout**) | `layout.reset` | – |
| Зберегти макет (**Save Layout**) | `layout.save` | – |
| Вибрати робоче середовище макета (**Select Layout Workspace**) | `layout.workspace.select` | – |

## `library.*`

| Команда | Id | Панель інструментів |
|---|---|---|
| Застосувати запис локальної бібліотеки (**Apply Local Library Entry**) | `library.apply` | – |
| Експорт бібліотеки проєкту (**Export Design Library**) | `library.export` | – |
| Перевірити локальну бібліотеку (**Inspect Local Library**) | `library.inspect` | – |

## `material.*`

| Команда | Id | Панель інструментів |
|---|---|---|
| Фізичний матеріал (**Physical Material**) | `material.assign` | ТВЕРДЕ ТІЛО › ЗМІНИТИ |
| Новий фізичний матеріал (**New Physical Material**) | `material.create` | – |
| Видалити фізичний матеріал (**Delete Physical Material**) | `material.delete` | – |
| Редагувати фізичний матеріал (**Edit Physical Material**) | `material.edit` | – |
| Перевірити фізичний матеріал (**Inspect Physical Material**) | `material.inspect` | – |
| Список матеріалів (**List Materials**) | `material.list` | – |
| Спрямований модуль пружності (**Directional Elastic Modulus**) | `material.properties.directional` | – |
| Перевірити дані фізичного матеріалу (**Validate Physical Material Data**) | `material.properties.validate` | – |

## `mesh.*`

| Команда | Id | Панель інструментів |
|---|---|---|
| Перетворити сітку (**Convert Mesh**) | `mesh.convert` | – |
| Зменшити сітку (**Reduce Mesh**) | `mesh.reduce` | – |
| Стек перерізів (**Section Stack**) | `mesh.section_stack` | – |

## `model.*`

| Команда | Id | Панель інструментів |
|---|---|---|
| Список елементів тіла (**List Body Features**) | `model.body_features` | – |
| Список ребер (**List Edges**) | `model.edges` | – |
| Список граней (**List Faces**) | `model.faces` | – |
| Зчитати сітку тіла (**Read Body Mesh**) | `model.mesh` | – |
| Список різьб (**List Threads**) | `model.threads` | – |

## `motion.*`

| Команда | Id | Панель інструментів |
|---|---|---|
| Видалити дослідження руху (**Delete Motion Study**) | `motion.delete` | – |
| Експорт дослідження руху (**Export Motion Study**) | `motion.export` | – |
| Експорт анімації руху (**Export Motion Animation**) | `motion.export_animation` | – |
| Перетинання під час руху (**Motion Interference**) | `motion.interference` | – |
| Список досліджень руху (**List Motion Studies**) | `motion.list` | – |
| Відтворити дослідження руху (**Play Motion Study**) | `motion.play` | – |
| Графік дослідження руху (**Plot Motion Study**) | `motion.plot` | – |
| Симулювати рух (**Simulate Motion**) | `motion.simulate` | – |
| Дослідження руху (**Motion Study**) | `motion.study` | ТВЕРДЕ ТІЛО › ЗБІРКА |
| Траєкторія руху (**Motion Trace**) | `motion.trace` | ТВЕРДЕ ТІЛО › ЗБІРКА |
| Редагувати траєкторію руху (**Edit Motion Trace**) | `motion.trace.edit` | – |
| Зберегти траєкторію руху (**Keep Motion Trace**) | `motion.trace.keep` | – |

## `note.*`

| Команда | Id | Панель інструментів |
|---|---|---|
| Додати нотатку (**Add Note**) | `note.add` | – |
| Видалити нотатку (**Delete Note**) | `note.delete` | – |
| Список нотаток (**List Notes**) | `note.list` | – |
| Редагувати нотатку (**Edit Note**) | `note.update` | – |

## `occurrence.*`

| Команда | Id | Панель інструментів |
|---|---|---|
| Вирівняти входження (**Align Occurrence**) | `occurrence.align` | – |
| Тип специфікації (**Bill of Materials Type**) | `occurrence.bom_type` | – |
| Вставити (Екземпляр) (**Paste (Instance)**) | `occurrence.copy` | – |
| Перетягнути входження (**Drag Occurrence**) | `occurrence.drag` | – |
| Зафіксувати (**Ground**) | `occurrence.ground` | – |
| Перемістити входження (**Move Occurrence**) | `occurrence.move` | – |
| Фізичні властивості входження (**Occurrence Physical Properties**) | `occurrence.properties` | – |
| Перемістити до компонента (**Move to Component**) | `occurrence.reparent` | – |

## `panel.*`

| Команда | Id | Панель інструментів |
|---|---|---|
| Запустити дію заголовка панелі (**Run Panel Header Action**) | `panel.action` | – |
| Активувати вкладку панелі (**Activate Panel Tab**) | `panel.activate` | – |
| Закрити панель (**Close Panel**) | `panel.close` | – |
| Згорнути розділ панелі (**Collapse Panel Section**) | `panel.collapse` | – |
| Закрити швидкий перегляд панелі (**Dismiss Panel Peek**) | `panel.dismiss` | – |
| Відкріпити панель (**Float Panel**) | `panel.float` | – |
| Сфокусувати панель (**Focus Panel**) | `panel.focus` | – |
| Сфокусувати наступну панель (**Focus Next Panel**) | `panel.focus.next` | – |
| Сфокусувати попередню панель (**Focus Previous Panel**) | `panel.focus.previous` | – |
| Список панелей (**List Panels**) | `panel.list` | – |
| Перемістити панель (**Move Panel**) | `panel.move` | – |
| Перемістити панель у наступну зону (**Move Panel to Next Zone**) | `panel.move.next_zone` | – |
| Прикріпити власний розділ панелі (**Redock Native Panel Section**) | `panel.native_close` | – |
| Відкрити панель (**Open Panel**) | `panel.open` | – |
| Швидкий перегляд згорнутої панелі (**Peek Collapsed Panel**) | `panel.peek` | – |
| Витягти панель (**Pop Out Panel**) | `panel.popout` | – |
| Скинути роздільник панелі (**Reset Panel Sash**) | `panel.reset_pair` | – |
| Змінити розмір розділу панелі (**Resize Panel Section**) | `panel.resize` | – |
| Змінити розмір роздільника панелі (**Resize Panel Sash**) | `panel.resize_pair` | – |
| Змінити розмір роздільника панелі вниз (Вниз) (**Resize Panel Sash Down (Down)**) | `panel.sash.down` | – |
| Змінити розмір роздільника панелі вліво (Вліво) (**Resize Panel Sash Left (Left)**) | `panel.sash.left` | – |
| Скинути сфокусований роздільник панелі (**Reset Focused Panel Sash**) | `panel.sash.reset` | – |
| Змінити розмір роздільника панелі вправо (Вправо) (**Resize Panel Sash Right (Right)**) | `panel.sash.right` | – |
| Змінити розмір роздільника панелі вгору (Вгору) (**Resize Panel Sash Up (Up)**) | `panel.sash.up` | – |
| Перемкнути сфокусовану панель (**Toggle Focused Panel**) | `panel.toggle` | – |

## `parameters.*`

| Команда | Id | Панель інструментів |
|---|---|---|
| Додати параметр користувача (**Add User Parameter**) | `parameters.add` | – |
| Змінити параметри (**Change Parameters**) | `parameters.change` | ТВЕРДЕ ТІЛО › ЗМІНИТИ |
| Закоментувати параметр (**Comment Parameter**) | `parameters.comment` | – |
| Завершити вираз (**Complete Expression**) | `parameters.complete` | – |
| Видалити параметр (**Delete Parameter**) | `parameters.delete` | – |
| Експорт параметрів (**Export Parameters**) | `parameters.export` | – |
| Улюблений параметр (**Favorite Parameter**) | `parameters.favorite` | – |
| Графік параметра (**Parameter Graph**) | `parameters.graph` | – |
| Імпорт параметрів (**Import Parameters**) | `parameters.import` | – |
| Список параметрів (**List Parameters**) | `parameters.list` | – |
| Перемістити параметр (**Move Parameter**) | `parameters.move` | – |
| Перейменувати параметр (**Rename Parameter**) | `parameters.rename` | – |
| Користувачі параметра (**Parameter Users**) | `parameters.users` | – |

## `parts.*`

| Команда | Id | Панель інструментів |
|---|---|---|
| Вставити кріплення (**Insert Fastener**) | `parts.fastener` | ТВЕРДЕ ТІЛО › ВСТАВИТИ (**SOLID › INSERT**) |
| Вставити деталь (**Insert Part**) | `parts.insert` | – |
| Стандартні деталі (**Standard Parts**) | `parts.library` | – |
| Змінити розмір деталі (**Change Part Size**) | `parts.resize` | – |
| Вирішити посадкові місця кріплень (**Resolve Fastener Seats**) | `parts.seats` | – |

## `plugin.*`

| Команда | Id | Панель інструментів |
|---|---|---|
| Перевірити плагін (**Check Plugin**) | `plugin.check` | – |
| Редагувати операцію плагіна (**Edit Plugin Operation**) | `plugin.edit` | – |
| Дозволи плагіна (**Plugin Approvals**) | `plugin.grants` | – |
| Перевірити плагін (**Inspect Plugin**) | `plugin.inspect` | – |
| Встановити плагін (**Install Plugin**) | `plugin.install` | – |
| Список плагінів (**List Plugins**) | `plugin.list` | – |
| Попередньо скомпілювати плагін (**Precompile Plugin**) | `plugin.precompile` | – |
| Попередній перегляд плагіна (**Plugin Preview**) | `plugin.preview` | – |
| Видалити плагін (**Remove Plugin**) | `plugin.remove` | – |
| Відкликати дозволи плагіна (**Revoke Plugin Approvals**) | `plugin.revoke` | – |
| Запустити плагін (**Run Plugin**) | `plugin.run` | – |
| Список інструментів плагіна (**List Plugin Tools**) | `plugin.tools` | – |

## `pointcloud.*`

| Команда | Ідентифікатор | Панель інструментів |
|---|---|---|
| Видалити хмару точок (**Delete Point Cloud**) | `pointcloud.delete` | – |
| Відхилення хмари точок (**Point Cloud Deviation**) | `pointcloud.deviation` | – |
| Редагувати хмару точок (**Edit Point Cloud**) | `pointcloud.edit` | – |
| Вставити хмару точок (**Insert Point Cloud**) | `pointcloud.insert` | ТВЕРДЕ ТІЛО (**SOLID**) › ВСТАВКА (**INSERT**) |
| Хмари точок (**Point Clouds**) | `pointcloud.list` | – |
| Перезавантажити хмару точок (**Reload Point Cloud**) | `pointcloud.reload` | – |

## `pulley.*`

| Команда | Ідентифікатор | Панель інструментів |
|---|---|---|
| Вставити шків (**Insert Pulley**) | `pulley.insert` | – |

## `render.*`

| Команда | Ідентифікатор | Панель інструментів |
|---|---|---|
| Багатошарове старіння поверхні (**Layered Surface Aging**) | `render.aging.describe` | – |
| Бекенди рендерингу (**Render Backends**) | `render.backends` | – |
| Рендерити всі кадри (**Render All Shots**) | `render.batch` | РЕНДЕРИНГ (**RENDER**) › ПАКЕТНА ОБРОБКА (**BATCH**) |
| Кадрувати об’єкт рендерингу (**Frame Render Subject**) | `render.camera.fit` | – |
| Перевірити камеру рендерингу (**Inspect Render Camera**) | `render.camera.get` | – |
| Встановити камеру рендерингу (**Set Render Camera**) | `render.camera.set` | – |
| Скасувати рендеринг (**Cancel Render**) | `render.cancel` | – |
| Зберегти прозоре покриття (**Save Clear Coat**) | `render.coat.bind` | – |
| Видалити прозоре покриття (**Remove Clear Coat**) | `render.coat.unbind` | – |
| Порівняти зображення (**Compare Images**) | `render.compare` | РЕНДЕРИНГ › РЕЗУЛЬТАТ (**RESULT**) |
| Перемістити роздільник порівняння рендерингу (**Move Render Comparison Divider**) | `render.compare.divider` | – |
| Об’єктив та творчі ефекти (**Lens and Creative Effects**) | `render.effects.describe` | – |
| Встановити середовище рендерингу (**Set Render Environment**) | `render.environment.set` | – |
| Експортувати зображення рендерингу (**Export Render Image**) | `render.export` | – |
| Перевірити джерело HDR (**Inspect HDR Source**) | `render.hdr.inspect` | – |
| Застосувати непрозорий вигляд з бібліотеки (**Apply Library Opaque Appearance**) | `render.library.appearance.apply` | – |
| Перевірити ресурс бібліотеки рендерингу (**Inspect Render Library Resource**) | `render.library.describe` | – |
| Застосувати вбудоване середовище HDR (**Apply Built-in HDR Environment**) | `render.library.environment.apply` | – |
| Огляд бібліотеки рендерингу (**Browse Render Library**) | `render.library.list` | – |
| Підготувати фізичний еталон (**Prepare Physical Reference**) | `render.library.physical.prepare` | – |
| Перевірити оригінальну карту поверхні (**Inspect Original Surface Map**) | `render.library.preview` | – |
| Застосувати авторське студійне освітлення (**Apply Authored Studio Lights**) | `render.library.studio.apply` | – |
| Підготувати авторське студійне освітлення (**Prepare Authored Studio Lights**) | `render.library.studio.prepare` | – |
| Зберегти прив’язку поверхні (**Save Surface Binding**) | `render.library.surface.bind` | – |
| Підготувати авторські карти поверхні (**Prepare Authored Surface Maps**) | `render.library.surface.prepare` | – |
| Видалити прив’язку поверхні (**Remove Surface Binding**) | `render.library.surface.unbind` | – |
| Знайти цілі бібліотеки рендерингу (**Find Render Library Targets**) | `render.library.targets` | – |
| Додати джерело світла (**Add Light**) | `render.lights.add` | – |
| Дублювати джерело світла рендерингу (**Duplicate Render Light**) | `render.lights.duplicate` | – |
| Список джерел світла рендерингу (**List Render Lights**) | `render.lights.list` | – |
| Приглушити джерело світла (**Mute Light**) | `render.lights.mute` | СЦЕНА РЕНДЕРИНГУ (**RENDER SCENE**) › ДЖЕРЕЛА СВІТЛА (**LIGHTS**) |
| Видалити джерело світла рендерингу (**Remove Render Light**) | `render.lights.remove` | – |
| Налаштувати джерело світла рендерингу (**Set Render Light**) | `render.lights.set` | – |
| Ізолювати джерело світла (**Solo Light**) | `render.lights.solo` | СЦЕНА РЕНДЕРИНГУ › ДЖЕРЕЛА СВІТЛА |
| Зберегти оптичну прив’язку (**Save Optical Binding**) | `render.optics.bind` | – |
| Видалити оптичну прив’язку (**Remove Optical Binding**) | `render.optics.unbind` | – |
| Встановити розмір вихідного файлу рендерингу (**Set Render Output Size**) | `render.output.size` | – |
| Перевірити запит на рендеринг (**Check Render Request**) | `render.preflight` | – |
| Копіювати звіт перевірки рендерингу (**Copy Render Check Report**) | `render.preflight.copy` | – |
| Застосувати вбудовану студію (**Apply Native Studio**) | `render.preset.apply` | – |
| Переглянути вбудовану студію (**Review Native Studio**) | `render.preset.resolve` | – |
| Переглянути фіксований бюджет вибірки (**Review Fixed Sampling Budget**) | `render.quality.prepare` | – |
| Закрити зображення рендерингу (**Close Render Image**) (Escape) | `render.result.close` | – |
| Копіювати зображення рендерингу (**Copy Render Image**) | `render.result.copy` | – |
| Відхилити результат рендерингу (**Discard Render Result**) | `render.result.discard` | – |
| Зберегти відображений результат рендерингу (**Retain Displayed Render Result**) | `render.result.pin` | – |
| Змінити градацію лінійного майстер-файлу (**Regrade Linear Master**) | `render.result.regrade` | – |
| Вибрати результат рендерингу (**Select Render Result**) | `render.result.select` | – |
| Переглянути зображення рендерингу (**View Render Image**) | `render.result.view` | – |
| Перевірити сцену рендерингу (**Inspect Render Scene**) | `render.scene` | РЕНДЕРИНГ › СЦЕНА (**SCENE**) |
| Застосувати камеру рендерингу (**Apply Render Camera**) | `render.settings.apply` | – |
| Зберегти налаштування рендерингу з HDR (**Save Render Settings with HDR**) | `render.settings.capture_hdr` | – |
| Налаштування рендерингу (**Render Settings**) | `render.settings.get` | – |
| Зберегти налаштування рендерингу (**Save Render Settings**) | `render.settings.set` | – |
| Дублювати кадр рендерингу (**Duplicate Render Shot**) | `render.shot.duplicate` | – |
| Видалити кадр рендерингу (**Remove Render Shot**) | `render.shot.remove` | – |
| Перейменувати кадр рендерингу (**Rename Render Shot**) | `render.shot.rename` | – |
| Зберегти фізичне тло рендерингу (**Save Physical Render Background**) | `render.stage.backdrop` | – |
| Видалити сцену рендерингу (**Remove Render Stage**) | `render.stage.clear` | – |
| Зберегти площину основи рендерингу (**Save Render Ground**) | `render.stage.ground` | – |
| Рендерити зображення (**Render Image**) (R) | `render.start` | РЕНДЕРИНГ › ЗОБРАЖЕННЯ (**IMAGE**) |
| Прогрес рендерингу (**Render Progress**) | `render.status` | – |
| Імпортувати карти поверхні (**Import Surface Maps**) | `render.surface.import` | – |
| Список вбудованих зображень поверхні (**List Embedded Surface Images**) | `render.texture.list` | – |
| Видалити вбудоване зображення поверхні (**Remove Embedded Surface Image**) | `render.texture.remove` | – |

## `scan.*`

| Команда | Ідентифікатор | Панель інструментів |
|---|---|---|
| Вирівняти скан (**Align Scan**) | `scan.align` | ТВЕРДЕ ТІЛО (**SOLID**) › ЗМІНИТИ (**MODIFY**) |

## `select.*`

| Команда | Ідентифікатор | Панель інструментів |
|---|---|---|
| Вибрати все (**Select All**) (Ctrl+A) | `select.all` | – |
| Вибрати межу (**Select Boundary**) | `select.boundary` | – |
| Очистити вибір (**Clear Selection**) | `select.clear` | – |
| Вибрати цикл ребер (**Select Edge Loop**) | `select.edge_loop` | – |
| Фільтр вибору (**Selection filter**) | `select.filter` | – |
| Інвертувати вибір (**Invert Selection**) | `select.invert` | – |
| Режим вибору (**Selection Mode**) | `select.mode` | – |
| Вибрати однаковий вигляд (**Select Same Look**) | `select.same_look` | – |
| Вибрати (**Select**) | `select.set` | – |
| Вибрати гострі ребра (**Select Sharp Edges**) | `select.sharp_edges` | – |

## `selection.*`

| Команда | Ідентифікатор | Панель інструментів |
|---|---|---|
| Видалити (**Delete**) | `selection.delete` | – |
| Отримати вибір (**Get Selection**) | `selection.get` | – |

## `settings.*`

| Команда | Ідентифікатор | Панель інструментів |
|---|---|---|
| Застосувати профіль налаштувань (**Apply Settings Profile**) | `settings.profile.apply` | – |
| Видалити профіль налаштувань (**Delete Settings Profile**) | `settings.profile.delete` | – |
| Експортувати профіль налаштувань (**Export Settings Profile**) | `settings.profile.export` | – |
| Імпортувати профіль налаштувань (**Import Settings Profile**) | `settings.profile.import` | – |
| Профілі налаштувань (**Settings Profiles**) | `settings.profile.list` | – |
| Перейменувати профіль налаштувань (**Rename Settings Profile**) | `settings.profile.rename` | – |
| Зберегти профіль налаштувань (**Save Settings Profile**) | `settings.profile.save` | – |

## `shaft_spline.*`

| Команда | Ідентифікатор | Панель інструментів |
|---|---|---|
| Шліцьовий вал (**Shaft Spline**) | `shaft_spline.insert` | ТВЕРДЕ ТІЛО (**SOLID**) › СТВОРЕННЯ (**CREATE**) |

## `storage.*`

| Команда | Ідентифікатор | Панель інструментів |
|---|---|---|
| Видалити файл плагіна (**Delete Plugin File**) | `storage.delete_blob` | – |
| Читати дані плагіна (**Read Plugin Data**) | `storage.get` | – |
| Список даних плагіна (**List Plugin Data**) | `storage.list` | – |
| Оновити дані плагіна (**Patch Plugin Data**) | `storage.patch` | – |
| Встановити дані плагіна (**Set Plugin Data**) | `storage.set` | – |

## `tab.*`

| Команда | Ідентифікатор | Панель інструментів |
|---|---|---|
| Застосувати макет вигляду (**Apply View Layout**) | `tab.layout.apply` | – |
| Список збережених макетів вигляду (**List Saved View Layouts**) | `tab.layout.list` | – |
| Видалити збережений макет вигляду (**Remove Saved View Layout**) | `tab.layout.remove` | – |
| Перейменувати збережений макет вигляду (**Rename Saved View Layout**) | `tab.layout.rename` | – |
| Зберегти макет вигляду (**Save View Layout**) | `tab.layout.save` | – |
| Показати вигляд (**Show View**) | `tab.view.activate` | – |
| Показати вигляд поруч (**Show View Beside**) | `tab.view.beside` | – |
| Закрити вигляд (**Close View**) | `tab.view.close` | – |
| Закрити інші вигляди (**Close Other Views**) | `tab.view.close_others` | – |
| Закрити вигляди праворуч (**Close Views to the Right**) | `tab.view.close_right` | – |
| Згорнути вигляди (**Collapse Views**) | `tab.view.collapse` | – |
| Дублювати вигляд (**Duplicate View**) | `tab.view.duplicate` | – |
| Однакові розміри (**Equal Sizes**) | `tab.view.equal_sizes` | – |
| Показати вигляди разом (**Show Views Together**) | `tab.view.layout` | – |
| Зв’язати камери між виглядами (**Link Cameras Between Views**) | `tab.view.link` | – |
| Список виглядів (**List Views**) | `tab.view.list` | – |
| Перемістити вигляд (**Move View**) | `tab.view.move` | – |
| Перемістити вигляд у вікно (**Move View to Window**) (Ctrl+Alt+W) | `tab.view.move_to_window` | – |
| Відкрити інший вигляд (**Open Another View**) (Ctrl+T) | `tab.view.open` | – |
| Відкрити вигляд у новому вікні (**Open View in New Window**) (Ctrl+Alt+O) | `tab.view.pop_out` | – |
| Перейменувати вигляд (**Rename View**) (F2) | `tab.view.rename` | – |
| Повторно відкрити закритий вигляд (**Reopen Closed View**) (Ctrl+Shift+T) | `tab.view.reopen` | – |
| Скинути всі камери (**Reset All Cameras**) | `tab.view.reset_cameras` | – |
| Чисте вікно (Презентація) (**Clean Window (Present)**) (F11) | `tab.window.clean` | – |
| Закрити вікно (**Close Window**) | `tab.window.close` | – |
| Показати вікно (**Show Window**) | `tab.window.focus` | – |
| Список вікон (**List Windows**) | `tab.window.list` | – |
| Перемістити вікно на дисплей (**Move Window to Display**) | `tab.window.move_to_display` | – |
| Отримати параметри вікна (**Get Window Options**) | `tab.window.options` | – |
| Перейменувати вікно (**Rename Window**) | `tab.window.rename` | – |
| Встановити параметри вікна (**Set Window Options**) | `tab.window.set_options` | – |

## `ui.*`

| Команда | Ідентифікатор | Панель інструментів |
|---|---|---|
| Налаштувати панель програми... (**Customize App Bar...**) | `ui.appBarCustomize` | – |
| Скинути панель програми (**Reset App Bar**) | `ui.appBarReset` | – |
| Увімкнути/вимкнути асистента (**Toggle Assistant**) (Ctrl+Shift+A) | `ui.assistant` | – |
| ОК у діалоговому вікні (**Dialog OK**) | `ui.dialog_ok` | – |
| Пошук команд (**Search Commands**) (S) | `ui.palette` | – |
| Показати/приховати вибір (**Show/Hide Selection**) (V) | `ui.toggle_visibility` | – |

## `view.*`

| Command | Id | Toolbar |
|---|---|---|
| Амбієнтна оклюзія (Ambient Occlusion) | `view.ambient_occlusion` | – |
| Кути огляду (View Angles) | `view.angle_readout` | – |
| Відновити іменований вигляд (Restore Named View) | `view.apply` | – |
| Вигляд ззаду (Back View) (Ctrl+2) | `view.back` | – |
| Вигляд знизу (Bottom View) (Ctrl+6) | `view.bottom` | – |
| Дерево браузера (Browser Tree) | `view.browser` | – |
| Видалити іменований вигляд (Delete Named View) | `view.delete` | – |
| Вписати (Fit) (End) | `view.fit` | – |
| Встановити орієнтацію вигляду (Set View Orientation) | `view.frame` | – |
| Вигляд спереду (Front View) (Ctrl+1) | `view.front` | – |
| Графічний пресет (Graphics Preset) | `view.graphics_preset` | – |
| Сітка (Grid) | `view.grid` | – |
| Тінь на землі (Ground Shadow) | `view.ground_shadow` | – |
| Макет стрічки історії (History layout) | `view.history_layout` | – |
| Початковий вигляд (Home View) (Home) | `view.home` | – |
| Показати приховані ізольовані деталі (Show Isolated-Away Parts) | `view.isolate_others` | – |
| Ізометричний вигляд (Isometric View) (Ctrl+7) | `view.isometric` | – |
| Макет робочого середовища (Workspace layout) | `view.layout` | – |
| Вигляд зліва (Left View) (Ctrl+3) | `view.left` | – |
| Список іменованих виглядів (List Named Views) | `view.list` | – |
| Навігація у вікні перегляду (Navigate View) | `view.navigate` | – |
| Панель навігації (Navigation Bar) | `view.navigation_bar` | – |
| Користувацький навігатор вигляду (Custom View Navigator) | `view.navigator` | – |
| Наступна вкладка (Next Tab) (Ctrl+Tab) | `view.next_tab` | – |
| Перпендикулярно до виділеного (Normal to Selection) | `view.normal_to` | – |
| Режим обертання камери (Orbit Mode) | `view.orbit_mode` | – |
| Осі початку координат на все вікно перегляду (Origin Axes Across the Whole View) | `view.origin_axes_across_view` | – |
| Режим панорамування (Pan Mode) | `view.pan_mode` | – |
| Бібліотека деталей (Parts library) | `view.parts_library` | – |
| Перспективний вигляд (Perspective view) | `view.perspective` | – |
| Вибір променем (Pick by Ray) | `view.pick` | – |
| Змінити розмір площини (Resize Plane) | `view.plane_size` | – |
| Попередня вкладка (Previous Tab) (Ctrl+Shift+Tab) | `view.previous_tab` | – |
| Перейменувати іменований вигляд (Rename Named View) | `view.rename` | – |
| Браузер рендеру (Render Browser) | `view.render_browser` | – |
| Перемістити панель рендеру (Move Render Dock) | `view.render_dock` | РЕНДЕР (RENDER) › СЦЕНА (SCENE) |
| Вигляд фокуса рендеру (Render Focus View) | `view.render_focus` | – |
| Напрямні кадру рендеру (Render Frame Guides) | `view.render_frame` | – |
| Інспектор рендеру (Render Inspector) | `view.render_inspector` | – |
| Призупинити або відновити рендер у реальному часі (Pause or Resume Live Render) | `view.render_live` | – |
| Рендер виділеного (Render selection) | `view.render_select` | – |
| Сцена рендеру (Render Stage) | `view.render_stage` | – |
| Скинути початковий вигляд (Reset Home View) | `view.reset_home` | – |
| Лише вкладки стрічки (Ribbon Tabs Only) | `view.ribbon_tabs_only` | – |
| Вигляд справа (Right View) (Ctrl+4) | `view.right` | – |
| Новий іменований вигляд (New Named View) | `view.save` | – |
| Масштабна лінійка (Scale Bar) | `view.scale_bar` | – |
| Встановити компас вигляду (Set View Compass) | `view.set_compass` | – |
| Встановити поточний вигляд як початковий (Set Current View as Home) | `view.set_home` | – |
| Стрічка знімків (Shots Strip) | `view.shots_strip` | – |
| Безперервне обертання камери (Continuous Orbit) | `view.spin` | – |
| Деталі статусу вікна перегляду (Viewport Status Details) | `view.status_details` | – |
| Елементи статусу вікна перегляду (Viewport Status Items) | `view.status_items` | – |
| Інструмент навігації (Navigation Tool) | `view.tool` | – |
| Масштабування перетягуванням (Drag to Zoom) | `view.tool.zoom` | – |
| Скинути всі вкладки панелі інструментів (Reset All Toolbar Tabs) | `view.toolbar_reset_all` | – |
| Вигляд зверху (Top View) (Ctrl+5) | `view.top` | – |
| Візуальний стиль (Visual Style) | `view.visual_style` | – |
| Режим масштабування (Zoom Mode) | `view.zoom_mode` | – |

## `weld.*`

| Command | Id | Toolbar |
|---|---|---|
| Зварювання (Weld) | `weld.create` | ЗВАРНІ ДЕТАЛІ (WELDMENTS) › СТВОРЕННЯ (CREATE) |
| Видалити зварювання (Delete Weld) | `weld.delete` | – |

## `window.*`

| Command | Id | Toolbar |
|---|---|---|
| Використовувати параметри вікна за замовчуванням (Use Window Options as Default) | `window.options.use_as_default` | – |
