<a id="writing-a-plugin"></a>

# Написання плагіна

Цей посібник проведе вас від порожньої папки до двох робочих плагінів: команди, яка додає пластину до відкритого проєкту, та імпортера, який відкриває файл іншого формату як новий проєкт. Третій приклад додає закріплену панель до плагіна команди. Він охоплює маніфест, інтерфейс WIT, збирання компонента, дозволи, ліміти, перевірку, тестування та встановлення.

Довідковою інформацією для всього описаного тут є [Плагіни](https://github.com/tangency-labs/solidcraft/blob/main/docs/plugins.md) (розміщення, діалоги, ліміти пакетів, імпортери, експортери) та [довідник середовища виконання](../../../plugin-runtime.md) (виконання та область видимості файлів). Їхня архітектура описана в [RFC 0002](../../../rfcs/0002-plugins.md).

<a id="what-a-plugin-is"></a>

## Що таке плагін

Плагін — це папка (поширюється як `.zip`), що містить маніфест, `plugin.json`, та один компонент WebAssembly. SolidCraft запускає цей компонент у пісочниці:

- **Плагін команди** (**command plugin**) виконує власні команди SolidCraft (ті, що в `solidcraft-cli commands`, які також використовують клієнти MCP) у відкритому проєкті. Один запуск — це один крок для скасування (undo), а в разі помилки нічого не змінюється.
- **Імпортер** (**importer**) читає файл у форматі, який SolidCraft не підтримує, і створює проєкт SolidCraft. Проєкт відкривається як новий, незбережений, зі звітом про те, що не вдалося перенести.
- **Експортер** (**exporter**) записує відкритий проєкт у файл формату, який SolidCraft не підтримує для запису. Він зчитує проєкт за допомогою команд лише для читання і повертає байти файлу; SolidCraft записує їх туди, куди вказав користувач. Див. [Експортери](https://github.com/tangency-labs/solidcraft/blob/main/docs/plugins.md#exporters).

Плагін ніколи не має доступу до мережі. Він читає та записує файли лише в тих папках, які дозволив користувач, і працює в межах лімітів ресурсів (fuel), пам'яті та часу. Він не містить коду інтерфейсу користувача: SolidCraft малює його діалогове вікно на основі схеми вводу з маніфесту.

Плагіни можна писати будь-якою мовою, яка компілюється в компонент WebAssembly. У цьому посібнику використовується Rust.

Обидва приклади є у вихідному коді SolidCraft, у `docs/book/plugin-examples`, і збираються з поточним WIT при кожній його зміні (`cargo xtask plugin-examples`), тому наведений тут код гарантовано компілюється.

<a id="start-from-a-template"></a>

## Почніть із шаблону

[Шаблон плагіна SolidCraft](https://github.com/AlpDmr/solidcraft-plugin-template), який підтримується спільнотою, надає робочий плагін команди на Rust, тестові сценарії, скрипти збирання для Linux, macOS та Windows, а також робочий процес релізу для GitHub Actions. Натисніть «Використати цей шаблон» (**Use this template**), вкажіть ідентифікатор вашого плагіна, назву, опис та репозиторій `updates.github` у `plugin.json`, а потім дотримуйтесь інструкцій зі збирання. Перевірте версії SolidCraft та WIT на відповідність цільовій версії. Кроки нижче пояснюють ту саму структуру пакета, якщо ви віддаєте перевагу початку з порожньої папки.

<a id="what-you-need"></a>

## Що вам знадобиться

1. Rust із цільовою платформою WebAssembly: `rustup target add wasm32-unknown-unknown`.
2. `wasm-tools`, який обгортає модуль WebAssembly як компонент: `cargo install wasm-tools`.
3. `solidcraft-cli`, що постачається разом із SolidCraft. Він перевіряє та тестує плагіни.

<a id="lay-out-the-folders"></a>

## Структура папок

Тримайте пакет (те, що постачається) окремо від вихідного коду (того, що його збирає):

```text
plate-maker/            the package: what the .zip holds
  plugin.json
  plate-maker.wasm      the built component
  tests/                the plugin's test cases (left out of the .zip)
plate-maker-src/        the Rust crate that builds the component
  Cargo.toml
  src/lib.rs
  wit/plugin.wit        copied from SolidCraft
```

Папка пакета називається відповідно до `id` плагіна.

<a id="step-1-the-manifest"></a>

## Крок 1: маніфест

Створіть `plate-maker/plugin.json`:

```json
{
  "id": "plate-maker",
  "name": "Plate Maker",
  "version": "0.1.0",
  "description": "Adds a square plate.",
  "capabilities": ["commands@0.2"],
  "runtime": {
    "module": "plate-maker.wasm",
    "commands": ["solid.box"],
    "entries": [{
      "name": "plate",
      "effect": "edit",
      "input_schema": {"type": "object", "properties": {
        "size": {"type": "number", "title": "Size", "default": 40, "minimum": 1, "unit": "mm"},
        "thickness": {"type": "number", "title": "Thickness", "default": 3, "minimum": 0.1, "unit": "mm"}
      }},
      "slots": [{"kind": "ribbon", "name": "Model"}]
    }],
    "limits": {"fuel": 1000000000, "memory_mib": 32, "deadline_ms": 5000}
  }
}
```

| Поле | Опис |
|---|---|
| `id` | Від 1 до 64 малих літер, цифр і дефісів. Папка пакета має цю назву. |
| `name`, `version`, `description` | Те, що бачить користувач: щонайбільше 80, 32 та 240 символів відповідно. |
| `capabilities` | Інтерфейси хоста, які використовує плагін: `commands@0.2` для плагіна команди, `formats@0.2` для імпортера чи експортера, плюс `evaluate@0.2` для імпортера, який перевіряє свій результат. Плагіни, зібрані для версії 0.1, продовжують працювати. |
| `runtime.module` | Ім'я файлу компонента, поруч із `plugin.json`. |
| `runtime.commands` | Кожна команда SolidCraft, яку викликає плагін, за точним ідентифікатором. Будь-що інше буде відхилено. |
| `runtime.entries` | Те, що пропонує плагін. Кожен запис має `name`, `effect` (`edit`, або `read` для того, що лише читає), `input_schema` (JSON-схема об'єкта) та необов'язкові `slots`. |
| `runtime.limits` | Ресурси (fuel), пам'ять, виклики хоста команд і час обчислень гостьової системи, які може використати один запуск (див. [Ліміти](#limits)). |
| `runtime.permissions` | Що ще йому потрібно (див. [Дозволи](#permissions)). Не вказуйте це поле, якщо нічого не потрібно. |

Схема вводу — це діалогове вікно запису: SolidCraft малює поле для кожної властивості з `title`, `default`, лімітами та `unit`, і передає значення плагіну у форматі JSON. Поле також може приймати геометрію, вибрану у вікні перегляду (viewport), випадний список або зображення для кожного варіанта: див. [Плагіни](https://github.com/tangency-labs/solidcraft/blob/main/docs/plugins.md#integration-apis). `slots` розміщують запис на вкладці стрічки (ribbon) або в меню «Файл» (**File**) чи «Довідка» (**Help**); у будь-якому разі кожен запис є в меню «Плагіни» (**Plugins**).

<a id="step-2-the-crate"></a>

## Крок 2: крейт

Створіть крейт поруч із папкою пакета:

```sh
cargo new --lib plate-maker-src
cd plate-maker-src
cargo add wit-bindgen serde_json
```

У `Cargo.toml` зробіть його бібліотекою, яку зможе завантажити WebAssembly, і збережіть невеликий розмір релізної збірки:

```toml
[lib]
crate-type = ["cdylib"]

[profile.release]
opt-level = "s"
lto = true
strip = true
```

<a id="step-3-the-interface"></a>

## Крок 3: інтерфейс

Файл WIT — це контракт між SolidCraft і плагіном: що плагін може викликати і що він повинен експортувати. Скопіюйте його з вихідного коду SolidCraft, `crates/craft-plugin/wit/plugin.wit`, у папку `wit` крейта:

```sh
mkdir wit
cp <SolidCraft source>/crates/craft-plugin/wit/plugin.wit wit/plugin.wit
```

Його пакет — `craft:plugin@0.2.0`, і він має три світи (worlds):

- `command-plugin` імпортує `commands` (запуск команди SolidCraft), `log`, `control` (прогрес і скасування), `files` (дозволені папки) та `clock`, а також експортує `entry`, чий метод `execute(entry, params)` SolidCraft викликає з іменем запису та його параметрами у форматі JSON.
- `importer-plugin` імпортує `source` (файл, що відкривається), `design` (куди потрапляє новий проєкт), `evaluate`, `log`, `control` та `clock`, а також експортує `importer`.
- `exporter-plugin` імпортує `commands` (лише команди для читання, перелічені в його маніфесті), `log`, `control` та `clock`, а також експортує `formats-provider`, чий метод `export-file(slot, options)` повертає байти файлу.

Помилки є варіантом `plugin-error`: `permission-denied`, `command-failed`, `limit-exceeded`, `invalid-input`, `unsupported` та інші вказують на свою причину, і користувач бачить їх після назви плагіна. Повертайте `unsupported` для валідного файлу або опції, яку ваш плагін не обробляє («модель не має твердих тіл»); `invalid-input` призначений для пошкоджених вхідних даних.

<a id="step-4-write-the-component"></a>

## Крок 4: напишіть компонент

`src/lib.rs`:

```rust
wit_bindgen::generate!({ path: "wit", world: "command-plugin" });

use craft::plugin::commands;
use craft::plugin::types::{FieldFailure, PluginError};
use exports::craft::plugin::entry::Guest;
use serde_json::{Value, json};

struct Plugin;

impl Guest for Plugin {
    fn execute(entry: String, params: String) -> Result<String, PluginError> {
        let params: Value = serde_json::from_str(&params).map_err(|e| invalid("params", e))?;
        match entry.as_str() {
            "plate" => {
                let size = params["size"].as_f64().unwrap_or(40.0);
                let thickness = params["thickness"].as_f64().unwrap_or(3.0);
                let args = json!({"length": size, "width": size, "height": thickness});
                // The same command, parameters and reply as `solidcraft-cli exec solid.box`.
                commands::run("solid.box", &args.to_string())?;
                Ok(json!({"plate": [size, size, thickness]}).to_string())
            }
            _ => Err(invalid("entry", format!("no entry `{entry}`"))),
        }
    }
}

fn invalid(field: &str, reason: impl ToString) -> PluginError {
    PluginError::InvalidInput(FieldFailure { field: field.into(), reason: reason.to_string() })
}

export!(Plugin);
```

`commands::run` приймає ідентифікатор команди та її параметри у форматі JSON і повертає відповідь також у JSON.
`solidcraft-cli commands` виводить список усіх команд із їхніми параметрами, а `solidcraft-cli exec <id>
'{...}'` випробовує одну з них на порожній моделі. Коли команда відхиляє вхідні дані (тіло, якого не існує,
або занадто товста стінка для деталі), `commands::run` повертає помилку, а модель залишається такою, якою була
до виконання цієї команди: плагін може спробувати щось інше. Повернення помилки з точки входу (або використання `?`
у ній) завершує виконання, і SolidCraft скасовує все, що було зроблено під час цього запуску. Те саме відбувається
у разі відсутності дозволу, перевищення ліміту або скасування, навіть якщо плагін обробляє помилку.

<a id="step-5-build-it"></a>

## Крок 5: зберіть його

У папці `plate-maker-src`:

```sh
cargo build --release --target wasm32-unknown-unknown
wasm-tools component new target/wasm32-unknown-unknown/release/plate_maker_src.wasm -o ../plate-maker/plate-maker.wasm
cd ..
```

Збирайте для `wasm32-unknown-unknown`, а не для цільової платформи WASI: SolidCraft не компонує WASI, тому
компонент, який імпортує будь-що з нього, буде відхилено. `wasm-tools component new` перетворює модуль на компонент.
Кроки після цього виконуються в папці, яка містить `plate-maker` та `plate-maker-src`.

<a id="step-6-check-it"></a>

## Крок 6: перевірте його

```sh
solidcraft-cli plugin check plate-maker
```

```text
plate-maker 0.1.0 (command plugin): no problems
entry   plate-maker.plate (command; fields: size, thickness)
```

`plugin check` виконує перевірки, які SolidCraft здійснює під час встановлення та запуску плагіна, але без фактичного
запуску самого плагіна: перевіряється маніфест і його розмір, дозволи, ліміти відносно обмежень програми, а також те,
чи може SolidCraft скомпонувати цей компонент (його world та версія WIT, з якої його було зібрано). Для кожної проблеми
пропонується спосіб її вирішення, і якщо є хоча б одна, команда завершує роботу з помилкою:

```text
plate-maker 0.1.0 (command plugin): 1 error(s), 0 warning(s)
error   runtime.permissions.net: asks for network access (net)
        fix: Remove "net": SolidCraft gives plugins no network access. Read and write files through named folder grants instead.
```

Вона приймає папку пакета або файл `.zip`, а прапорець `--json` виводить те саме у вигляді даних — відповідь
команди `plugin.check` (яку також можуть викликати клієнти MCP). Якщо вказано папку, `tests/` та приховані файли
ігноруються, оскільки вони не потрапляють до `.zip`.

<a id="step-7-test-it"></a>

## Крок 7: протестуйте його

Тести плагіна — це файли JSON у його папці `tests`, по одному тестовому випадку на файл. Створіть
`plate-maker/tests/default-plate.json`:

```json
{
  "entry": "plate",
  "params": {"size": 40, "thickness": 3},
  "expect": {
    "reply": {"result": {"plate": [40, 40, 3]}},
    "model": {"body_count": 1, "total": {"volume_mm3": 4800}}
  }
}
```

і запустіть їх:

```sh
solidcraft-cli plugin test plate-maker
```

```text
pass  default-plate (plate), 41 ms
plate-maker 0.1.0: 1 passed, 0 failed, 0 skipped
```

`plugin test` спочатку перевіряє пакет, як це робить `plugin check`, і встановлює його в тимчасову
папку за допомогою власного інсталятора SolidCraft. Потім кожен випадок запускається в новому сеансі,
через ту саму команду `plugin.run` (або `file.import` для імпортера), яку використовує програма, з її
реальними лімітами. Для вас нічого не встановлюється, і ваші файли залишаються недоторканими. Тестовий випадок — це:

| Поле | Опис |
|---|---|
| `entry` | Точка входу для запуску. |
| `params` | Параметри команди або налаштування імпортера. За замовчуванням `{}`. |
| `design` | Команда виконується на цій моделі в папці `tests`. За замовчуванням: порожня модель. Збережена там модель у форматі `.json` не зчитується як тестовий випадок. |
| `file` | Імпортер відкриває цей файл у папці `tests`. |
| `grants` | Те, що затвердив користувач: `command_groups`, `folders` (`[{"name", "read", "write", "from"}]`, кожна з яких є новою папкою або копією `from` у `tests`), `input_folder` та `memory_mib`. За замовчуванням: усе, що запитує маніфест, як це затверджує встановлення. |
| `expect.error` | Виконання завершується з такою помилкою: `permission_denied`, `command_failed`, `limit_exceeded` (або, точніше, `exhausted`, коли вичерпано бюджет, і `over_ceiling`, коли програма відхилила його до запуску), `invalid_input`, `unsupported`, `trap`, `cancelled` або `any`. За замовчуванням: успішне виконання. |
| `expect.message` | Текст, який містить помилка. |
| `expect.reply` | Значення, які містить відповідь: для `plugin.run` це `{"result": <what the entry returned>}`; для `file.import` це `bodies`, `features`, `errors` та `loss_report`. |
| `expect.model` | Значення, які `inspect.measure` видає для отриманої моделі, як їх виводить `solidcraft-cli eval`: `body_count`, `total.volume_mm3`, кожне тіло. |
| `expect.files` | Файли, які записав плагін, у вигляді `<folder name>/<path>`. |
| `expect.tolerance` | Наскільки може відхилятися число: відносне або абсолютне значення менше 1. За замовчуванням 1e-6. |

Очікуваний об'єкт потребує лише тих ключів, які ви вкажете; масив потребує кожного елемента. Точка входу без
тестового випадку запускається один раз із типовими значеннями її полів, якщо їй більше нічого не потрібно,
інакше вона пропускається. `--json` виводить результат (успіх чи невдача) для кожного випадку як дані, а
`--out DIR` зберігає отриману модель і журнал кожного випадку для детальнішого вивчення. Команда завершує
роботу з помилкою, якщо випадок не проходить тест, тому завдання CI може її запускати; `--require-cases`
також призводить до помилки виконання, якщо точку входу пропущено, тому CI виявляє точки входу, які ніхто
не тестував. Якщо передати файл `.zip`, `plugin test` запускає випадки з папки `tests/`, яку містить `.zip`;
архів `.zip` із Кроку 8 не містить їх, тому тестуйте папку.

<a id="step-8-install-it"></a>

## Крок 8: встановіть його

Запакуйте пакет в архів, без його тестів:

```sh
cd plate-maker && zip -r ../plate-maker.zip plugin.json plate-maker.wasm && cd ..
```

У SolidCraft відкрийте Налаштування › Плагіни (**Preferences › Plugins**), виберіть Встановити плагін… (**Install plugin…**)
і вкажіть файл `.zip`. На екрані підтвердження показано, що запитує плагін; кнопка Встановити (**Install**) затверджує це.
Точка входу одразу з'являється в меню плагінів та на вкладці моделі. Програма встановлює його за допомогою `plugin.install`,
яка ніколи не відкриває діалогове вікно: спочатку надішліть `"dry_run": true`, щоб переглянути, що вона запитує (див.
[Встановлення](https://github.com/tangency-labs/solidcraft/blob/main/docs/plugins.md#installing)).

<a id="check-every-push-and-publish-releases"></a>

## Перевіряйте кожен push та публікуйте релізи

У CI вашого репозиторію збирайте компонент із використанням WIT від тієї версії SolidCraft, яку ви
підтримуєте. Виконайте ці перевірки для папки зібраного пакета перед створенням його інсталяційного архіву:

```sh
solidcraft-cli plugin check plate-maker
solidcraft-cli plugin test plate-maker --require-cases
```

Використовуйте реліз CLI, який відповідає WIT, з яким ви збираєте компонент. Для точки входу без явного
тестового випадку друга команда за можливості виконує димове тестування (smoke test) з її типовими значеннями.
`--require-cases` позначає як помилкові ті точки входу, які не мають ані тестового випадку, ані придатних
типових значень, і будь-який невдалий тест призводить до помилки команди. Додайте явні тестові випадки для
поведінки, від якої ви залежите. Запакуйте маніфест, компонент і необхідні ресурси, залишивши тести у
вихідному репозиторії. Для автоматизації релізів:

1. Встановіть `updates.github` у маніфесті на `owner/name` вашого репозиторію.
2. Підвищте `version` до нової версії у форматі `major.minor.patch` і позначте коміт тегом із цією версією
   (наприклад, `v0.2.0`).
3. Виконайте збірку та перевірки, наведені вище, а потім опублікуйте стабільний реліз на GitHub із перевіреним
   архівом, прикріпленим як `<id>.zip` або `<id>-<version>.zip`. Перевірте архів за допомогою
   `solidcraft-cli plugin check` перед публікацією.
4. Переконайтеся, що ресурс релізу має хеш SHA-256, вказаний GitHub. SolidCraft використовує цей хеш
   для перевірки завантажень.

Див. [Оновлення](https://github.com/tangency-labs/solidcraft/blob/main/docs/plugins.md#updates) щодо вимог до версій та архівів.

<a id="permissions"></a>

## Дозволи

Плагін запитує все, що виходить за межі відкритого проєкту, у `runtime.permissions`, а користувач схвалює це під час встановлення:

```json
"permissions": {
  "command_groups": ["file"],
  "files": [{"name": "exports", "write": true}],
  "clock": true
}
```

- `command_groups`: команди, що виходять за межі відкритого проєкту, об'єднані в групи: `file` (збереження, експорт, імпорт, бібліотеки), `doc` (відкриття, створення або перемикання проєктів), `app` (налаштування, вікно) та `plugin` (інші плагіни). Щоб викликати команду з певної групи, ця група має бути вказана тут і дозволена користувачем. Команда `file` або `doc` може звертатися до файлу в дозволеній папці у форматі `grant:<name>/<path>`, де `<name>` — це одна з назв у `files` нижче; будь-яка команда, окрім відомих інструментів читання вхідних даних (як-от `file.insert_step`), вимагає для цієї папки прав як на `read`, так і на `write`.
- `files`: іменовані папки, з яких плагін читає (`read`) або в які записує (`write`) через інтерфейс `files`, використовуючи назву та відносний шлях. Користувач вибирає кожну папку під час встановлення; інтерфейс `files` ніколи не розкриває плагіну її реальне розташування, проте відповідь або помилка команди `file` чи `doc` може містити повний шлях. Зміни записуються на диск лише в разі успішного виконання.
- `clock`: інтерфейс `clock` повідомляє поточний час; без цього дозволу він завжди повертає 0.
- `input_folder` (лише для імпортерів): дозволяє читати інші файли в папці файлу, що відкривається, наприклад, деталі збірки.
- `net` відхиляється. SolidCraft не надає плагінам доступу до мережі, тому компонент, який імпортує сокет або HTTP-інтерфейс, також буде відхилено.

Щоб протестувати відмову, обмежте `grants` у тестовому сценарії: якщо вказати `"grants": {}`, виклик, що потребує групи або папки, завершиться помилкою `permission_denied`.

<a id="limits"></a>

## Ліміти

| Ліміт | Команда | Імпортер |
|---|---|---|
| `fuel` (приблизно відповідає інструкціям WebAssembly) | до встановленої користувачем межі, за замовчуванням 100,000,000,000 | так само |
| `memory_mib` | від 1 до 4096; якщо значення перевищує межу користувача (за замовчуванням 128), він має схвалити це під час встановлення | так само |
| `deadline_ms` | за замовчуванням 5,000; аж до `max_deadline_ms` (за замовчуванням 30,000) | до більшого зі значень: `max_deadline_ms` або 600,000 |
| `host_calls` | за замовчуванням 256; аж до `max_host_calls` (за замовчуванням 256) | не використовується; виклики хоста для імпортерів мають власний фіксований ліміт |
| `stack_kib` | від 64 до 1024 | від 64 до 65,536 |
| Розмір компонента | 16 MiB | 64 MiB |
| `plugin.json` | 16 KiB | 16 KiB |
| Параметри та відповіді | по 1 MiB JSON на кожен | 1 MiB на читання або запис, 1 GiB на читання, 256 MiB на проєкт |

Виконання, яке перевищує ліміти `fuel`, пам'яті, викликів хоста, стека або часу (`deadline`), переривається з помилкою `exhausted`. У ній вказується вичерпаний ресурс та його обсяг (наприклад, «використано всі 100000 `fuel`, які запитувалися, виконання зупинено»), при цьому жодні зроблені зміни не зберігаються. Команда `plugin check` повідомляє, якщо запит перевищує встановлені в програмі межі, а `plugin test` виконується з урахуванням цих обмежень.

Ліміт часу (`deadline`) враховує лише гостьові обчислення, включно зі створенням екземпляра, і призупиняється під час виконання нативних операцій хоста. Тому команда, що виконується хвилину реального часу, не витрачає хвилину гостьового ліміту. Нативні команди мають власні ліміти та правила скасування. Увесь цикл виконання плагіна-команди залишається одним кроком скасування; будь-яка відмова скасовує всі зміни, навіть якщо гостьовий код перехоплює помилку.

Плагін, що виконує 300 команд, має запитувати щонайменше `"host_calls": 300` у `runtime.limits`. Користувачу потрібно буде збільшити значення «Макс. викликів хоста плагіном (**Max plugin host calls**)» у меню «Налаштування › Плагіни (**Preferences › Plugins**)» або задати `"max_host_calls": 300` у файлі, що передається до `solidcraft-cli --plugin-limits`. Ліміт часу так само використовує параметр «Макс. гостьовий час плагіна (мс) (**Max plugin guest time (ms)**)» та `max_deadline_ms`. Зміна будь-якого з цих лімітів у маніфесті вимагає нового хешу перевіреного вмісту та повторного схвалення. Збільшення межі на стороні хоста не збільшує автоматично запит пакета і не запускає його. Формат файлу запуску описано в розділі [налаштування лімітів хоста](../../../plugin-runtime.md#change-the-host-ceilings-without-rebuilding).

<a id="an-importer"></a>

## Імпортер

Імпортер перетворює файл на проєкт. Цей приклад відкриває файли `.box` — текстові файли, що містять довжину, ширину та висоту паралелепіпеда (наприклад, `20 10 3`).

Маніфест, `box-importer/plugin.json`:

```json
{
  "id": "box-importer",
  "name": "Box Importer",
  "version": "0.1.0",
  "capabilities": ["formats@0.2"],
  "runtime": {
    "module": "box-importer.wasm",
    "commands": [],
    "entries": [{"name": "convert", "kind": "importer", "extensions": ["box"]}],
    "limits": {"fuel": 1000000000, "memory_mib": 32, "deadline_ms": 10000}
  }
}
```

Точки входу імпортера мають `"kind": "importer"` та містять перелік розширень файлів, які вони відкривають (малими літерами, без крапки). Імпортер не викликає жодних команд; його `input_schema` (за наявності) визначає його параметри.

Компонент реалізує світ `importer-plugin`. Він читає файл через інтерфейс `source` фрагментами розміром не більше 1 MiB і записує проєкт SolidCraft через `design`. Файл проєкту — це те, що зберігає SolidCraft: файл `.sc` або той самий проєкт у вигляді звичайного JSON. Щоб побачити JSON-структуру проєкту, побудуйте його за допомогою скрипта та збережіть як `.json`: `solidcraft-cli run box.json --save design.json`, де `box.json` містить `{"commands": [{"command": "solid.box", "params": {"length": 20, "width": 10, "height": 3}}]}`. Значення `format` скопіюйте з проєкту, збереженого у вашій версії SolidCraft.

```rust
wit_bindgen::generate!({ path: "wit", world: "importer-plugin" });

use craft::plugin::types::{FieldFailure, PluginError};
use craft::plugin::{design, source};
use exports::craft::plugin::importer::Guest;
use serde_json::json;

struct Importer;

impl Guest for Importer {
    fn import_file(_entry: String, file: source::FileInfo, _options: String) -> Result<String, PluginError> {
        // The path "" is the file being opened.
        let mut bytes = Vec::new();
        while (bytes.len() as u64) < file.size {
            let chunk = source::read("", bytes.len() as u64, 1 << 20)?;
            if chunk.is_empty() {
                break;
            }
            bytes.extend_from_slice(&chunk);
        }
        let text = String::from_utf8(bytes).map_err(|e| invalid("file", e))?;
        let numbers: Vec<f64> = text.split_whitespace().map(str::parse).collect::<Result<_, _>>().map_err(|e| invalid("file", e))?;
        let [length, width, height] = numbers[..] else {
            return Err(invalid("file", "a .box file holds three numbers: length, width and height"));
        };
        let made = json!({
            "format": "solidcraft/57", "name": "", "units": "mm", "params": [],
            "features": [{"id": 1, "name": "Box1", "suppressed": false, "body_names": ["Body1"],
                "param_names": ["d1", "d2", "d3"], "type": "box", "corner": [0.0, 0.0, 0.0],
                "length": length.to_string(), "width": width.to_string(), "height": height.to_string(),
                "operation": "new_body"}],
            "next_id": 2, "reserved_body_names": ["Body1"], "next_component_color_index": 0
        });
        for chunk in made.to_string().as_bytes().chunks(1 << 20) {
            design::write(chunk)?;
        }
        // The loss report: what could not be carried over. A box loses nothing.
        Ok(json!({"summary": format!("A {length} x {width} x {height} mm box"), "items": []}).to_string())
    }
}

fn invalid(field: &str, reason: impl ToString) -> PluginError {
    PluginError::InvalidInput(FieldFailure { field: field.into(), reason: reason.to_string() })
}

export!(Importer);
```

Проєкт без імені отримує назву вихідного файлу. Звіт про втрати містить перелік усього, що імпортер не зміг перенести в оригінальному вигляді: `{"severity": "info|degraded|dropped", "title": "...", "subject": "...", "message": "...", "code": "..."}`, де `title` описує тип втрати зрозумілою для користувача мовою, а `code` — це ваш стабільний внутрішній код для цієї помилки. SolidCraft відображає по одному рядку для кожного `title`, починаючи з найкритичніших.

Зберіть та перевірте його, як і раніше. Його тест відкриває файл із папки `tests`: `box-importer/tests/small.box` містить `20 10 3`, а `box-importer/tests/small.json` виглядає так:

```json
{
  "entry": "convert",
  "file": "small.box",
  "expect": {
    "reply": {"bodies": 1, "loss_report": {"summary": "A 20 x 10 x 3 mm box"}},
    "model": {"total": {"volume_mm3": 600}}
  }
}
```

Пошкоджений файл — це також тестовий сценарій: наприклад, файл із вмістом `20 10` та очікуванням `"expect": {"error": "invalid_input"}`. Якщо файл валідний, але імпортер не може його конвертувати, він повертає `unsupported`, що SolidCraft відобразить як «Box Importer does not support part.box: ...».

Після встановлення меню «Файл › Відкрити (**File › Open**)» пропонуватиме файли `.box`, а команди `doc.open` та `file.import` зможуть їх відкривати. Імпортер, що конвертує великий файл, може запитати більше гостьового часу на обчислення (`deadline_ms` до 600,000 за стандартною політикою хоста, або більше, якщо збільшити `max_deadline_ms`), стека (`stack_kib`) та пам'яті; детальніше див. [Імпортери](https://github.com/tangency-labs/solidcraft/blob/main/docs/plugins.md#importers), де також описано читання інших файлів збірки та перевірку результату за допомогою `evaluate`.

<a id="a-plugin-with-a-panel"></a>

## Плагін із панеллю

Командний плагін також може відображати закріплену панель: таблицю, список, форму, кнопки та текст, які SolidCraft малює за допомогою власних елементів керування та теми. Плагін надсилає дані, а не пікселі чи код інтерфейсу. Клік на панелі запускає одну з точок входу (entries) плагіна як звичайну команду, тому агент може робити через MCP усе те саме, що людина робить на панелі.

Цей плагін, Job List, зберігає список завдань з обробки у відкритому проєкті та показує їх на панелі «Завдання» (**Jobs**). Кнопка «Додати» (**Add**) у групі «Плагіни» (**Plugins**) на вкладці «Модель» (**Model**) запитує назву завдання та діаметр інструмента. На панелі кнопка «Оновити» (**Refresh**) знову зчитує список, «Видалити» (**Remove**) видаляє вибране в таблиці завдання, «Очистити» (**Clear**) спорожнює список, а подвійний клік на завданні відкриває його значення у формі для їх зміни.

Маніфест, `job-list/plugin.json`:

```json
{
  "id": "job-list",
  "name": "Job List",
  "version": "0.1.0",
  "description": "Keeps a list of machining jobs in the design and shows it in a docked panel.",
  "capabilities": ["commands@0.2", "ui@0.1", "storage@0.1", "forms@0.1"],
  "runtime": {
    "module": "job-list.wasm",
    "data_format": 1,
    "commands": ["storage.get", "storage.set"],
    "entries": [
      {
        "name": "add",
        "effect": "edit",
        "input_schema": {"type": "object", "properties": {
          "name": {"type": "string", "title": "Job", "default": "Pocket"},
          "tool": {"type": "number", "title": "Tool diameter", "default": 6, "minimum": 0.1, "unit": "mm"}
        }}
      },
      {"name": "clear", "effect": "edit", "input_schema": {"type": "object", "properties": {}}},
      {"name": "refresh", "effect": "read", "input_schema": {"type": "object", "properties": {}}},
      {"name": "remove", "effect": "edit", "input_schema": {"type": "object", "properties": {}}},
      {"name": "edit", "effect": "read", "input_schema": {"type": "object", "properties": {}}},
      {
        "name": "update",
        "effect": "edit",
        "input_schema": {"type": "object", "additionalProperties": true, "properties": {
          "name": {"type": "string", "title": "Job"},
          "tool": {"type": "number", "title": "Tool diameter", "minimum": 0.1, "unit": "mm"}
        }}
      }
    ],
    "ui": {
      "ui_version": 1,
      "panels": [{
        "id": "jobs", "title": "Jobs", "zones": ["right", "bottom"],
        "layout": {"root": 0, "nodes": [
          {"widget": {"group": [1, 2]}},
          {"widget": {"toolbar": [
            {"label": "Refresh", "icon": null, "entry": "refresh"},
            {"label": "Remove", "icon": null, "entry": "remove"},
            {"label": "Clear", "icon": null, "entry": "clear"}
          ]}},
          {"widget": {"table": {
            "bind": "/jobs", "row_id": "id",
            "columns": [
              {"key": "name", "label": "Job", "unit": null},
              {"key": "tool", "label": "Tool", "unit": "length"}
            ],
            "select": "single", "on_select": null, "on_edit": "edit"
          }}}
        ]}
      }],
      "workspaces": []
    },
    "limits": {"fuel": 1000000000, "memory_mib": 32, "deadline_ms": 5000}
  }
}
```

Що нового порівняно з командним плагіном:

- `"ui@0.1"` у `capabilities` та `runtime.ui`: панелі, кожна з яких має `id`, заголовок (`title`), зони (`zones`), де вона може закріплюватися, та макет (`layout`). Макет — це плоский список віджетів (`nodes`), де дочірні елементи вказуються за індексом, тому `{"group": [1, 2]}` містить панель інструментів (toolbar) і таблицю. Кожен `entry`, який вказує віджет, є одним із `runtime.entries`.
- `"storage@0.1"` та `data_format`: завдання зберігаються в проєкті, записуються за допомогою команди `storage.set` і зчитуються за допомогою `storage.get`, тому кожна зміна є одним кроком скасування, і збережений проєкт їх зберігає. Див. [Дані плагіна в проєкті](https://github.com/tangency-labs/solidcraft/blob/main/docs/plugins.md#plugin-data-in-a-design).
- `"forms@0.1"`: дозволяє `edit` відкривати форму іншої точки входу плагіна, `update`, заповнену значеннями. Див. [Редагування збереженої операції через її звичайну форму](https://github.com/tangency-labs/solidcraft/blob/main/docs/plugins.md#edit-a-stored-operation-through-its-normal-form).
- Схема `update` має `"additionalProperties": true`, тому `id` завдання, для якого у формі немає поля, повертається разом зі значеннями, які застосував користувач.

Крейт створюється так само, як у Кроках 2 і 3. Компонент реалізує світ (world) `panel-plugin`: він експортує `entry`, як це робить команда, та `ui-provider`, чий метод `describe` повертає ті самі панелі, що й `runtime.ui` (під час кожного запуску перевіряється, чи вони збігаються). `job-list-src/src/lib.rs`:

```rust
wit_bindgen::generate!({ path: "wit", world: "panel-plugin" });

use craft::plugin::types::{Datum, FieldFailure, PluginError, Value as Cell};
use craft::plugin::ui::{self, ButtonSpec, Column, Declarations, DockZone, Layout, Node, PanelSpec, SelectionMode, TableSpec, UiEvent, Widget};
use craft::plugin::{commands, forms};
use serde_json::{Value, json};

struct Plugin;

impl exports::craft::plugin::entry::Guest for Plugin {
    fn execute(entry: String, params: String) -> Result<String, PluginError> {
        let params: Value = serde_json::from_str(&params).map_err(|e| invalid("params", e))?;
        let mut jobs = read_jobs()?;
        match entry.as_str() {
            "add" => {
                let name = params["name"].as_str().unwrap_or("Pocket");
                let tool = params["tool"].as_f64().unwrap_or(6.0);
                jobs.push(json!({"id": next_id(&jobs), "name": name, "tool": tool}));
                save(&jobs)?;
                ui::show_panel("jobs", true)?;
            }
            "clear" => {
                jobs.clear();
                save(&jobs)?;
            }
            "refresh" => {}
            // A press of Remove: `row` is the job selected in the table, or null.
            "remove" => {
                let row = selected_row(&params)?;
                jobs.retain(|job| job["id"] != row);
                save(&jobs)?;
            }
            // A double-click on a row: open `update`'s form filled with that job. The form opens
            // once this run has finished; nothing changes until the person applies it.
            "edit" => {
                let row = selected_row(&params)?;
                let job = jobs.iter().find(|job| job["id"] == row).ok_or_else(|| invalid("row", format!("no job `{row}`")))?;
                forms::open("update", &job.to_string())?;
            }
            // The form's Apply: `id` came from `edit` and is kept although the form has no field for it.
            "update" => {
                let id = params["id"].as_str().ok_or_else(|| invalid("id", "which job to change"))?;
                let job = jobs.iter_mut().find(|job| job["id"] == id).ok_or_else(|| invalid("id", format!("no job `{id}`")))?;
                job["name"] = params["name"].clone();
                job["tool"] = params["tool"].clone();
                save(&jobs)?;
            }
            _ => return Err(invalid("entry", format!("no entry `{entry}`"))),
        }
        show(&jobs)?;
        Ok(json!({"jobs": jobs.len()}).to_string())
    }
}

/// Write the jobs into the design: one undo step, saved with it.
fn save(jobs: &[Value]) -> Result<(), PluginError> {
    commands::run("storage.set", &json!({"document": {"jobs": jobs}}).to_string())?;
    Ok(())
}

/// The `row` of a panel event: the id of the table row it is about.
fn selected_row(params: &Value) -> Result<&str, PluginError> {
    params["row"].as_str().ok_or_else(|| invalid("row", "select a job in the table first"))
}

/// An id no job has: one past the highest number in use, so a removed job's id is not reused.
fn next_id(jobs: &[Value]) -> String {
    let highest = jobs.iter().filter_map(|job| job["id"].as_str()?.strip_prefix("job")?.parse::<u64>().ok()).max().unwrap_or(0);
    format!("job{}", highest + 1)
}

/// The jobs kept in the open design, oldest first.
fn read_jobs() -> Result<Vec<Value>, PluginError> {
    let reply: Value = serde_json::from_str(&commands::run("storage.get", "{}")?).map_err(|e| invalid("storage", e))?;
    Ok(reply["document"]["jobs"].as_array().cloned().unwrap_or_default())
}

/// Replace the panel's rows: one cell per path, "/jobs/<row>/<column>".
fn show(jobs: &[Value]) -> Result<(), PluginError> {
    let mut cells = Vec::new();
    for (row, job) in jobs.iter().enumerate() {
        let cell = |key: &str, value: Cell| Datum { path: format!("/jobs/{row}/{key}"), value };
        cells.push(cell("id", Cell::Text(job["id"].as_str().unwrap_or_default().into())));
        cells.push(cell("name", Cell::Text(job["name"].as_str().unwrap_or_default().into())));
        cells.push(cell("tool", Cell::Number(job["tool"].as_f64().unwrap_or_default())));
    }
    ui::clear_data("jobs")?;
    ui::set_data("jobs", &cells)
}

impl exports::craft::plugin::ui_provider::Guest for Plugin {
    /// The same panel as `runtime.ui` in plugin.json.
    fn describe() -> Declarations {
        let button = |label: &str, entry: &str| ButtonSpec { label: label.into(), icon: None, entry: entry.into() };
        let column = |key: &str, label: &str, unit: Option<&str>| Column { key: key.into(), label: label.into(), unit: unit.map(Into::into) };
        let table = TableSpec {
            bind: "/jobs".into(),
            row_id: "id".into(),
            columns: vec![column("name", "Job", None), column("tool", "Tool", Some("length"))],
            select: SelectionMode::Single,
            on_select: None,
            on_edit: Some("edit".into()),
        };
        let nodes = vec![
            Node { widget: Widget::Group(vec![1, 2]) },
            Node { widget: Widget::Toolbar(vec![button("Refresh", "refresh"), button("Remove", "remove"), button("Clear", "clear")]) },
            Node { widget: Widget::Table(table) },
        ];
        let panel =
            PanelSpec { id: "jobs".into(), title: "Jobs".into(), zones: vec![DockZone::Right, DockZone::Bottom], layout: Layout { root: 0, nodes } };
        Declarations { ui_version: 1, panels: vec![panel], workspaces: vec![] }
    }

    fn on_event(_event: UiEvent) -> Result<(), PluginError> {
        Ok(())
    }

    fn on_enter(_workspace: String) -> Result<(), PluginError> {
        Ok(())
    }

    fn on_exit(_workspace: String) -> Result<(), PluginError> {
        Ok(())
    }
}

fn invalid(field: &str, reason: impl ToString) -> PluginError {
    PluginError::InvalidInput(FieldFailure { field: field.into(), reason: reason.to_string() })
}

export!(Plugin);
```

Плагін заповнює панель за допомогою `ui::set-data`: одне типізоване значення на клітинку за шляхом на кшталт `/jobs/0/name`, з довжинами в мм. `clear-data` спорожнює її, а `show-panel` — відкриває. Дані панелі не зберігаються: вони очищаються під час закриття проєкту, саме тому на панелі є кнопка «Оновити», яка знову показує завдання з проєкту.

Натискання кнопки одразу запускає її точку входу, передаючи саме натискання як `params`: `{"panel": "jobs", "event": "press", "path": "refresh", "row": null, "value": null}`, де `path` — це точка входу кнопки. Кнопка не відкриває діалогове вікно точки входу, тому точка входу, яка потребує значень від користувача, наприклад `add`, відкривається з меню «Плагіни» або групи «Плагіни».

Коли вибрано рядок таблиці на панелі, натискання передає id цього рядка як `row`, тому кнопка «Видалити» знає, яке завдання видалити, без запиту; якщо рядок не вибрано, `row` має значення null, і `remove` просить вибрати його. Подвійний клік на рядку запускає точку входу таблиці `on_edit`, тобто `edit`, передаючи id рядка в такий самий спосіб. Сама по собі `edit` нічого не змінює: вона викликає `forms::open("update", ...)` зі значеннями завдання, і хост відкриває форму `update` після завершення виконання. Застосування форми запускає `update`, що змінює завдання як один крок скасування; її закриття нічого не змінює.

Зберіть, перевірте та встановіть його, як у Кроках 5–8. Його перший тест, `job-list/tests/add-job.json`, додає одне завдання. Ще три перевіряють відмови: «Видалити» або подвійний клік без вибраного рядка (`remove-without-selection.json`, `edit-without-row.json`) та застосування форми для завдання, якого немає в проєкті (`update-unknown-job.json`). `plugin test` запускає точку входу, яка не має тесту, з її типовими значеннями, що `edit` та `update` відхиляють, тому для них потрібні власні тести:

```json
{
  "entry": "add",
  "params": {"name": "Face", "tool": 50},
  "expect": {
    "reply": {"result": {"jobs": 1}}
  }
}
```

Панель закріплюється праворуч під час першого додавання завдання, відображаючи свій заголовок, назву плагіна та значок плагіна. Інші віджети, події, які надсилає кожен із них, та обмеження (вісім панелей на плагін, 512 віджетів на макет) описані в розділі [Закріплені панелі](https://github.com/tangency-labs/solidcraft/blob/main/docs/plugins.md#docked-panels).

<a id="when-something-goes-wrong"></a>

## Коли щось іде не так

| Симптом | Причина |
|---|---|
| `plugin check`: "this is a core WebAssembly module, not a component" | Пропущено крок `wasm-tools component new`. |
| `plugin check`: "component imports instance `wasi:...`" | Крейт зібрано для цільової платформи WASI, або він використовує щось зі `std`, що її потребує. Зберіть його для `wasm32-unknown-unknown`. |
| `plugin check`: "built against craft:plugin@..." | Файл WIT походить з іншої версії SolidCraft. Скопіюйте `plugin.wit` цієї версії та переберіть плагін. |
| Виконання завершується помилкою `permission_denied: command ... is not granted` | Команда відсутня у `runtime.commands`. |
| Виконання завершується помилкою `exhausted`: "it used all ... fuel" або "ran longer than its time limit" | Під час виконання було зроблено більше роботи, ніж дозволяють `limits`: збільште їх або зменште обсяг роботи за один запуск. |
| Виконання завершується помилкою `trap` | Плагін викликав паніку (panic) або досяг `unreachable`; у повідомленні вказано, де саме, і воно закінчується останніми рядками, які залогував плагін. Жодні результати виконання не зберігаються. Щоб побачити власне повідомлення про паніку, залогуйте його (див. нижче). |

<a id="show-a-panics-message"></a>

### Відображення повідомлення про паніку

Паніка зупиняє плагін до того, як він зможе повернути помилку, тому в повідомленні про збій вказується лише те, що відбулося переривання (trap).
Коли виконання завершується невдало, SolidCraft показує останні три рядки, які залогував плагін (перші 200 символів кожного), тому логуйте паніку за допомогою хука паніки (panic hook):

```rust
use craft::plugin::log::{self, Level};

fn log_panics() {
    std::panic::set_hook(Box::new(|panic| log::log(Level::Error, &panic.to_string())));
}
```

Викличте `log_panics()` першим у `execute` (в імпортері чи експортері — першим у функції, яку викликає SolidCraft). Тоді повідомлення про збій закінчуватиметься файлом, рядком і текстом повідомлення про паніку.
