<a id="test-harnesses"></a>

# Тестові середовища

`cargo xtask ci` запускає все, що має пройти запит на злиття (pull request): fmt, `xtask assets`, `xtask licences --check`, `xtask layers`, clippy з `-D warnings`, тести з профілем `ci` та перевірку збірки wasm. Як і запит на злиття, він залишає важкі тести та вибірку матриці дій для черги злиття (їх запускає `SOLIDCRAFT_TEST_HEAVY=1`), і збирає кожен спільний крейт окремо лише тоді, коли зміна може на нього вплинути, не запускаючи там його тести (їх запускає тестовий прогін робочого простору; `cargo xtask shared` запускає їх окремо).

Він нумерує кожен крок під час його початку та фіксує час його завершення (`ci: [7/17] clippy -D warnings: ok in 3m12s`), рахуючи лише ті кроки, які виконуються під час цього прогону, а в разі помилки вказує назву кроку. `--status-file PATH` також зберігає один рядок JSON про поточний крок у цьому файлі (`{"step":7,"total":17,"name":"clippy -D warnings","state":"running","seconds":0}`; стан може бути `running`, `ok` або `failed`), що зручно для скрипта чи агента, який відстежує тривалий прогін.

Clippy виконує збірку у власному цільовому каталозі (`target/clippy`), тому він і тестова збірка не перезбирають крейти одне одного.

`cargo xtask fast` — це перевірка перед комітом і пушем: вона перевіряє лише те, чого стосуються ваші зміни. Вона порівнює вашу гілку з `origin/main` (`--base REF` для іншої), враховуючи закомічені, незакомічені та невідстежувані файли, а також:

- форматує код;
- запускає швидкі перевірки `cargo xtask ci` (assets, lists, skills, layers, ui-containers, mesh-decisions, а також `shared`, `licences --check` та `icons` для того, на що може вплинути зміна);
- запускає `cargo clippy --workspace --all-targets --profile ci -- -D warnings`, ту саму збірку, що й `cargo xtask ci`, тому зміна, яка ламає інший крейт, усе одно призведе до помилки;
- тестує лише ті пакети, файли яких змінилися, відповідно до мапінгу `scripts/ci/affected.py --owners`, з профілем `local-ci` від nextest (він успадковує `ci`: без важких тестів), з тієї ж тестової збірки, що й `cargo xtask ci`, та оцінює результати на основі `tests/KNOWN_FAILING_TESTS`, як це робить CI;
- якщо змінився код у `solidcore/`, перевіряє власний робочий простір, як того вимагає solidcore/AGENTS.md §4: `cargo clippy --workspace --all-targets -- -D warnings`; тести кожного крейта solidcore, окрім `goldens` та `solidcore-ops`, які тестуються лише тоді, коли зміна їх стосується (поломка часто проявляється в крейті, якого зміна не торкнулася); а також перевірку wasm для `solidcore`;
- для зміни в ядрі запускає еталонні тести (goldens) модулів, вказаних за допомогою `--units` (ідентифікатори в рядку `Units:` вашого запиту на злиття, розділені комами: `cargo xtask fast --units <id,...>`); без `--units` замість цього виводить нагадування. Тестовий стенд ядра та пробний запуск публікації залишаються для CI.

`-p PACKAGE` (можна повторювати) натомість вибирає пакети для тестування, `--list` лише виводить те, що буде запущено, а аргументи після `--` передаються засобу виконання тестів (`cargo xtask fast -- sketch`). Кожен крок виконується навіть після того, як один із них завершився помилкою, а список помилок виводиться наприкінці: перевірте кожну з них на гілці `main`, перш ніж звинувачувати свої зміни. Якщо встановлено cargo-nextest, тести запускаються так само, як у CI для запитів на злиття: без важких тестів і вибірки матриці дій. Без нього тести відкочуються до `cargo test`, який запускає також важкі тести та тести документації, що займає набагато більше часу: спершу встановіть його (`cargo install --locked cargo-nextest`, https://nexte.st).

CI перевіряє решту. У запиті на злиття він тестує пакети, які залежать від вашого, і запускає web-offline-test; черга злиття (і `main`) додає збірку wasm для крейтів застосунку, тести документації, важкі тести та вибірку матриці дій, тому зелений прогін запиту на злиття не означає, що вони пройшли успішно.

| Тестове середовище | Де знаходиться | Що виявляє |
|---|---|---|
| Модульні тести та тести рушія | поруч із кодом, `*_tests.rs` | виміряні результати: об'єм, площа, кількість елементів топології порівняно з похідними значеннями |
| Ворожі вхідні дані | `hostile_params_never_panic`, `crates/engine/src/tests.rs` | кожна команда × кожен задокументований параметр (parameter) × сміттєві значення: помилки, ніколи не викликає паніку |
| Фаззинг ескізів | `crates/engine/tests/unit/cmd/sketch_fuzz_tests.rs` | випадкові ескізи (sketches), пропущені через розв'язувач і пошуковик профілів (profiles) |
| Сценарії інтерфейсу | `crates/ui-egui/tests/scenarios/*.json` | реальний застосунок у режимі headless: кліки, натискання клавіш, перетягування, перевірки |
| Тести компонування | `crates/ui-egui/tests/ui_layout.rs`, `window_widths.rs` | панелі та діалоги за будь-якої ширини вікна |
| Корпус файлів проєкту | `apps/solidcraft-cli/tests/corpus` | кожна збережена версія файлу досі відкривається та обчислюється так само |
| Переривання під час збереження | `apps/solidcraft-cli/tests/kill_mid_save.rs` | збереження, перерване в будь-який момент, залишає придатний для читання файл |
| Еталонні тести | `cargo xtask oracle` → [docs/oracle.md](oracle.md) | деталі, перебудовані з `tests/oracle/*/recipe.json`, порівнюються з аналітичними або очікуваними значеннями FreeCAD |

<a id="dependency-advisories"></a>

## Сповіщення щодо безпеки залежностей

Заплановані та запущені вручну прогони CI мають окреме завдання **Сповіщення щодо безпеки залежностей** (**Dependency advisories**), яке перевіряє сповіщення, блокування та джерела. Запит на злиття або група злиття, що змінює `Cargo.lock` або будь-який `Cargo.toml`, запускає те саме завдання лише для сповіщень, і тоді `ci` вимагає його успішного проходження; інші запити на злиття пропускають його, щоб нове сповіщення не призвело до помилки в непов'язаній зміні. Щоб запустити нічне сканування локально:

```sh
cargo install cargo-deny --version 0.20.2 --locked
cargo deny --locked check --warn unmaintained advisories bans sources
```

Закомічений файл `deny.toml` відхиляє вразливості та невідомі реєстри/git-джерела. Крейт, що не підтримується, відкликані версії та дублікати версій викликають попередження; ліцензії, як і раніше, перевіряються за допомогою `cargo xtask licences --check`. Переглядайте помилки, пов'язані зі сповіщеннями, та оновлюйте залежності замість того, щоб додавати широкі винятки. Перше сканування спонукало до оновлення quick-xml до версії 0.41.0 через [RUSTSEC-2026-0194](https://rustsec.org/advisories/RUSTSEC-2026-0194) та [RUSTSEC-2026-0195](https://rustsec.org/advisories/RUSTSEC-2026-0195).

Покриття виключає перевірку збігу версій для патчів локальних шляхів: `egui-wgpu` та `winit` у `vendor/`, а також вендорного ядра в `solidcore/`. Їхній закомічений код і патчі все одно потребують порівняння з їхніми апстрімами з дозвільними ліцензіями; зелене сканування не гарантує їхньої безпеки та не включає виправлення з апстріму автоматично.

<a id="ui-scenarios"></a>

## Сценарії інтерфейсу

Сценарій — це JSON-список кроків, що виконуються в реальному застосунку з контекстом egui в режимі headless:

```json
[
  {"start": "sketch.create"},
  {"click": {"plane": "XY"}},
  {"start": "sketch.rectangle.two_point"},
  {"click": {"sketch": [0, 0]}},
  {"click": {"sketch": [40, 30]}},
  {"expect": {"errors": 0}}
]
```

Новий файл у `crates/ui-egui/tests/scenarios/` підхоплюється автоматично. Щоб зафіксувати баг до його виправлення, додайте крок `{"pending": "why"}`; тоді його тест ігноруватиметься з цієї причини, а після виправлення цей крок видаляється.

<a id="ci-profile"></a>

## Профіль CI

CI запускає тести з `--profile ci`: легка оптимізація, таблиці рядків, без LTO та з вимкненими налагоджувальними перевірками, що збирається набагато швидше, ніж `--release`. Якщо тест падає лише у звичайній налагоджувальній збірці, вкажіть це в PR.

Запустіть `cargo xtask test`, щоб виконати збірку з цим профілем і запустити тестові бінарні файли паралельно, разом із тестами документації. Аргументи після `--` передаються кожному тестовому бінарному файлу, наприклад `cargo xtask test -- shell`. Щоб натомість запустити тестові бінарні файли послідовно, використовуйте `cargo test --workspace --profile ci`. На завантаженій машині встановіть `SOLIDCRAFT_TEST_JOBS=N`, щоб обмежити кількість тестових бінарних файлів і побічних команд, які виконуються одночасно; тоді кожен бінарний файл отримує `RUST_TEST_THREADS` та `ACTION_MATRIX_JOBS` зі значенням `max(1, cpus / N)`, щоб запущені бінарні файли ділили ресурси машини між собою, замість того, щоб кожен за замовчуванням використовував один робочий потік на ядро процесора. Самостійне встановлення `RUST_TEST_THREADS` або `ACTION_MATRIX_JOBS` перевизначає цей розподіл, а якщо залишити `SOLIDCRAFT_TEST_JOBS` невстановленим, зберігається початкова поведінка запуску всього одночасно.

<a id="test-level-scheduling-for-full-local-ci"></a>

## Планування на рівні тестів для повноцінного локального CI

Після встановлення [cargo-nextest](https://nexte.st/docs/installation/pre-built-binaries/), команда `cargo xtask ci` один раз збирає тести робочого середовища, а потім запускає кожен тест в окремому процесі з профілем nextest `local-ci`, який успадковує `ci`: фільтр за замовчуванням пропускає важкі тести, `-E` — вибірку матриці дій, а найдовші тести запускаються першими. Змінна `SOLIDCRAFT_TEST_HEAVY=1` запускає і те, і інше (тоді матриця дій стартує першою, з резервуванням слотів ЦП). Виконання не зупиняється після збою тесту і не повторює спроби, а результати звіряються з `tests/KNOWN_FAILING_TESTS`, як це робить CI. Тести з позначкою `#[ignore]` залишаються проігнорованими. Запускається один тест на кожен ЦП; `NEXTEST_TEST_THREADS` перевизначає це значення. Дочірні воркери матриці дій за замовчуванням використовують менше з двох значень: цей бюджет або кількість ядер ЦП хоста; `ACTION_MATRIX_JOBS` явно перевизначає цю кількість воркерів. У Windows пакети `solidcraft-gpu` та застосунків, а також тести UI offscreen/GPU використовують послідовну групу. Перевірка Wasm і тести документації все ще виконуються паралельно, а перевірка web-offline так само йде після успішного проходження native/Wasm/doc.

Раннер зберігає метадані Cargo та бінарних файлів у `target/xtask-nextest/` і повторно використовує їх для нативного запуску, звільняючи Cargo для виконання побічних перевірок. Nextest виводить результат і тривалість кожного тесту після його завершення. Без nextest або з `SOLIDCRAFT_TEST_RUNNER=libtest`, `cargo xtask ci` запускає кожен тестовий бінарний файл за допомогою libtest, як це робить `cargo xtask test`, включно з важкими тестами; `cargo xtask test` та його пересилання аргументів Cargo/libtest залишаються без змін. Невідомі імена раннерів викликають явну помилку.

<a id="ci-sharding-and-heavy-tests"></a>

## Шардування CI та важкі тести

На GitHub одне завдання збирає тести в архів [cargo-nextest](https://nexte.st/), а чотири завдання виконують по чверті тестів кожне (дві половини для pull request; `--partition slice:N/4`, налаштування у `.config/nextest.toml`), причому найповільніші тести йдуть першими; тести документації виконуються в окремому завданні. Pull request-и пропускають кілька важких тестів (кожен займає від однієї до дванадцяти хвилин); вони запускаються при кожному push у `main`, у нічних збірках та в `cargo xtask test` (а також у `cargo xtask ci` з `SOLIDCRAFT_TEST_HEAVY=1` або без nextest):

- `solidcraft-engine`: усе в `tests::robustness`,
  `pattern_suppress_tests::enclosure_arc_extinction_keeps_a_real_sharp_inner_lip_after_resize_and_reopen`,
  `pattern_suppress_tests::enclosure_datums_follow_wall_height_and_board_depth_with_material_proofs`,
  `cmd::plastic::tests::enclosure_snap_fit_follows_resized_front_wall`, контрактні тести `atomic_commands`
- `solidcraft-kernel`: `tests::boolean_identity_on_tangent_primitives`,
  `tspline::tests::hostile_tsplines_never_panic` та property-тести `boolean_props`
  (вони запускаються лише в нічному завданні «Property tests»: їхні вхідні дані випадкові, тому `main` їх також пропускає)
- `solidcraft-kernel-solidcore`: `step_export_bytes::step_export_keeps_its_bytes_and_reads_back`
  (близько пів хвилини; у черзі злиття, щоб зміна експортованого тексту STEP була помітна до її потрапляння в гілку, а також у pull request, що зачіпає код STEP або тестові файли STEP)
- сценарії `solidcraft-ui-egui`: `acceptance_sensor_enclosure`
- тести, які тривають понад хвилину на раннері CI (#25666):
  - `solidcraft-engine`: `cmd::drawing_revision::tests::hostile_revision_calls_are_refused`,
    `cmd::sketch_modify::tests::pattern_tests::a_pattern_too_large_to_solve_says_why`,
    `cmd::sheet::convert_tests::recognize::a_perforated_channel_read_back_from_step_finds_its_bends_and_holes`
  - `solidcraft-ui-egui`: `file_load_ui_tests::insert_design_reads_the_saved_design_while_the_window_draws`,
    `prefs::tests::smed_is_a_driver_choice_where_it_runs`
  - `solidcraft-kernel`: `tests::fillet_tabbed_plate_outer_loop_and_partial_selection_after_hole`
  - `solidcraft-smlib`: `core::blend_tests::a_curvature_round_takes_each_wedges_equal_area_in_one_call`
  - `solidcraft-feature-shaft-spline`: `tests::hostile::hostile_numbers_through_every_public_function_never_panic_or_hang`

Ще кілька тестів запускаються лише вночі та в робочому процесі Run (релізна перевірка їх також виконує); черга злиття та push-і в `main` їх теж пропускають (профіль `ci-merge` у `.config/nextest.toml`). Це тести геометрії, які тривали понад 45 с на раннері CI, тести сертифікованої геометрії (Certify geometry вимкнено за замовчуванням) і весь корпус іменування, з якого кожен запуск перевіряє фіксовану вибірку (`a_sample_of_the_corpus_names_alike_every_build_and_fails_where_a_reference_is_gone`):

- `solidcraft-cli`: `naming_corpus::corpus_designs_name_alike_every_build_and_fail_where_a_reference_is_gone`
  (пакет злиття, що змінює приклад проєкту або цей тест, також його запускає, а pull request, який додає або змінює проєкти, що зчитуються, запускає його лише на цих проєктах)
- `solidcraft-engine`: `tests::blend_fit::a_sliver_rim_along_a_round_on_an_extended_spline_wall_is_certified`,
  `tests::hostile_params_never_panic`,
  `cmd::features_more::tests::a_tapered_text_joins_a_block_on_its_face_or_hanging_over_its_edge`,
  `thread_tests::flat_flank_threads_on_holes_beside_each_other_all_build`,
  `cmd::shaft_spline::tests::hostile_parameters_never_panic_and_absurd_values_are_refused`,
  два `cmd::surface::tests::a_face_picked_on_a_*spline_wall_survives_a_change_of_the_spline`,
  чотири `cmd::features::patterns_tests::*_patterns_repeat_modelled_tapered_holes*`,
  `unit::cmd::thread_engagement::tests::modelled_threads_engage_as_cosmetic_ones_do`,
  `unit::cmd::thread_engagement::tests::a_moved_modelled_screw_takes_its_thread_record_along`,
  `unit::schema::surface_midsurface::tests::the_acceptance_stiffened_panel_pairs_its_drafted_walls_and_reports_its_lofts`,
  `unit::cmd::gears_tests::turning_a_double_helical_gear_into_a_ring_drops_the_flag_but_an_explicit_true_is_refused`
- `solidcraft-doc`: `eval::cost_tests::a_modelled_thread_on_holes_apart_matches_one_thread_per_hole`
- `solidcraft-kernel`: `sweep_rails_tests::a_rail_along_a_dense_polyline_joins_its_runs_in_a_balanced_union`,
  два `step_in::tests::a_coil_spring_wire_*`, `heal::tests::heal_and_offset_face_handle_more_than_max_points_split_edges`
- `solidcraft-smlib`: `ssi_corpus::solidcore_global_intersect_at_1e_6`
- `solidcraft-feature-forms`: `fitting::tests::a_form_fit_budget_error_names_a_tolerance_that_passes`
- `solidcraft-sketch`: `construct_tests::fan_polygons_mirror_without_the_seed`,
  `construct_tests::fan_polygons_keep_every_triangle_on_dimension_edits`

Матриця дій (**action matrix**) (`apps/solidcraft-cli/tests/action_matrix.rs`) випробовує кожну звичайну дію (ескіз, площина зміщення, витягування, отвір, ухил, оболонка, скруглення, фаска, допоміжна геометрія, переміщення, дзеркальне відображення, масив) на кожній грані, ребрі, вершині та тілі з корпусу проєктів і порівнює із зафіксованим базовим станом: дія, яка раніше проходила успішно, а тепер дає збій, призводить до провалу тесту. Кожен запуск перевіряє фіксовану вибірку; нічне завдання «Action matrix» виконує все повністю. Після виправлення запишіть те, що тепер проходить успішно, за допомогою `cargo xtask action-matrix --bless`. Результати та причини збоїв наведено на [сторінці матриці дій](https://github.com/bherbruck/solidcraft/blob/main/docs/action-matrix.md).

Щоб запустити рівно те, що виконується для pull request: `cargo nextest run --cargo-profile ci --profile ci`; `--profile ci-merge` для того, що виконується в черзі злиття, та `--ignore-default-filter` для повного набору. Новий тест, який триває понад хвилину на CI, може бути доданий до списку (`default-filter` у `.config/nextest.toml`), якщо він перевіряє надійність, а не повсякденну поведінку; тест геометрії, який триває понад 45 с, може бути доданий до нічного списку (фільтри обох профілів).
