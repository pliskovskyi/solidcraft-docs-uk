<a id="getting-started"></a>

# Початок роботи

SolidCraft працює на комп’ютері (Windows, macOS та Linux) або у веббраузері. Проєкти зберігаються як файли `.sc`.

<a id="desktop"></a>

## Десктопна версія

Завантажте інсталятор для вашої системи з [розділу Download у README](https://github.com/tangency-labs/solidcraft#download) або зі [сторінки релізів](https://github.com/tangency-labs/solidcraft/releases), а потім виконайте наведені нижче кроки для вашої операційної системи.

<a id="the-start-page"></a>

### Початкова сторінка

SolidCraft відкривається на початковій сторінці; іконка будиночка у верхньому лівому куті повертає до неї.

<img class="dark-ui" src="../media/getting-started/start.png" alt="Початкова сторінка, пронумерована від 1 до 6">
<img class="light-ui" src="../media/getting-started/start.light.png" alt="Початкова сторінка, пронумерована від 1 до 6">

**1** Новий проєкт у міліметрах (або в дюймах, поруч) · **2** Відкрити збережений проєкт ·
**3** Імпортувати файл STEP, IGES або сітку як новий проєкт · **4** Нещодавно відкриті проєкти ·
**5** Зразки для ознайомлення · **6** Меню «Файл» (**File**): збереження, експорт, налаштування (**Preferences**), сполучення клавіш (**Shortcuts**)

Зразок відкривається як звичайний проєкт, який можна змінювати; достатньо просто клікнути на його плитку.

<video src="../media/getting-started/sample.mp4" autoplay loop muted playsinline controls width="100%" aria-label="Клік по плитці Sample Plate на початковій сторінці: зразок відкривається, і вигляд обертається, щоб оглянути його з усіх боків"></video>

Далі [Огляд вікна](ui-tour.md) покаже, що і де знаходиться, а [Ескізування крок за кроком](sketching.md#step-by-step) допоможе розпочати створення власної деталі.

<a id="installing-on-windows"></a>

### Встановлення на Windows

Інсталятор (`solidcraft-windows-x64.msi`, також доступний для ARM64 та 32-розрядних ПК) запитає, для кого встановлюється SolidCraft:

- **Встановити для всіх користувачів** (**Install for all users (needs admin)**), типовий варіант: у `C:\Program Files\SolidCraft`, зі створенням запису в меню «Пуск», прив’язкою файлів `.sc` та посилань `solidcraft://` для всіх користувачів комп’ютера. Windows запитає дозвіл адміністратора.
- **Встановити тільки для мене** (**Install just for me**): у `%LocalAppData%\Programs\SolidCraft`, зі створенням запису в меню «Пуск», прив’язкою файлів `.sc`, посилань `solidcraft://` та додаванням `solidcraft-cli` до PATH лише для вашого облікового запису. Права адміністратора не потрібні.

Тихе встановлення, оновлення та наявність обох типів встановлення на одному комп’ютері описані в [довіднику зі встановлення](install-reference.md#windows).

### macOS

Відкрийте релізний файл `.dmg` для вашого Mac (`aarch64` для процесорів Apple, `x86_64` для Intel) і перетягніть `SolidCraft.app` у папку «Програми» (Applications).

Релізний `.dmg` підписаний за допомогою Developer ID та нотаризований Apple, а сама програма та образ диска містять квиток нотаризації, тому macOS відкриває SolidCraft у звичайному режимі, навіть без доступу до інтернету.

Копія, яку ви зібрали самостійно, або версія з форку без ключів підпису, підписується ad hoc і не проходить нотаризацію, тому macOS блокує її перший запуск із повідомленням «SolidCraft неможливо відкрити, оскільки Apple не може перевірити програму на наявність шкідливого ПЗ». Відкрийте **Системні параметри › Приватність і безпека** (**System Settings › Privacy & Security**), прокрутіть униз до повідомлення про SolidCraft, натисніть **Усе одно відкрити** (**Open Anyway**) і підтвердьте: після цього програма відкриватиметься нормально.

### Linux AppImage

Зробіть завантажений файл `.AppImage` виконуваним і відкрийте його. Під час першого запуску він додасть SolidCraft до меню вашого робочого столу. Якщо програма не запускається, перегляньте [довідник зі встановлення](install-reference.md#linux-appimage).

<a id="linux-apt-repository"></a>

### APT-репозиторій для Linux

У Debian, Ubuntu, Mint, Pop!_OS та інших дистрибутивах на базі Debian (x86-64 та ARM64, glibc 2.35 або новішої версії: Ubuntu 22.04, Debian 12 і новіші) достатньо один раз додати apt-репозиторій SolidCraft, і команда `sudo apt update && sudo apt upgrade` встановлюватиме кожен новий реліз, як і будь-який інший пакунок:

```sh
sudo apt install -y curl gpg
curl -fsSL https://apt.solidcraft.io/solidcraft.gpg | sudo gpg --dearmor --yes -o /usr/share/keyrings/solidcraft.gpg
echo "deb [signed-by=/usr/share/keyrings/solidcraft.gpg] https://apt.solidcraft.io stable main" | sudo tee /etc/apt/sources.list.d/solidcraft.list
sudo apt update
sudo apt install solidcraft
```

### Linux Flatpak

Встановіть Flatpak за допомогою менеджера пакунків вашого дистрибутива. Щоб встановлена програма отримувала оновлення, додайте Flathub для необхідного середовища виконання Freedesktop та джерело застосунку SolidCraft до того ж самого користувацького середовища:

```sh
flatpak remote-add --user --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo
flatpak remote-add --user --if-not-exists solidcraft https://docs.solidcraft.io/flatpak/solidcraft.flatpakrepo
flatpak install --user solidcraft io.tangencylabs.solidcraft
flatpak run io.tangencylabs.solidcraft
```

### Linux Snap

В Ubuntu та інших дистрибутивах із підтримкою snapd завантажте з останнього релізу [Snap-пакунок для x86-64](https://github.com/tangency-labs/solidcraft/releases/latest/download/solidcraft-linux-x86_64.snap) або [Snap-пакунок для ARM64](https://github.com/tangency-labs/solidcraft/releases/latest/download/solidcraft-linux-aarch64.snap). Відкрийте термінал у папці завантажень і встановіть пакунок для вашого комп’ютера.

Для x86-64:

```sh
sudo snap install --dangerous ./solidcraft-linux-x86_64.snap
```

Для ARM64:

```sh
sudo snap install --dangerous ./solidcraft-linux-aarch64.snap
```

Програми, встановлені через Snap, не оновлюються автоматично; деталі описані в [довіднику зі встановлення](install-reference.md#linux-snap).

<a id="building-it-yourself"></a>

### Самостійна збірка

Щоб зібрати SolidCraft із вихідного коду, встановіть [rustup](https://rustup.rs/), який завантажить версію Rust, закріплену в репозиторії (`rust-toolchain.toml`, 1.99.1), під час першого запуску `cargo` у ньому:

```sh
git clone https://github.com/tangency-labs/solidcraft && cd solidcraft
cargo run --release -p solidcraft -- --sample   # opens with a sample part
```

Команда `solidcraft part.step` відкриває файл STEP, IGES, 3MF, STL або OBJ як новий проєкт, а `solidcraft design.sc` відкриває збережений проєкт. Збірки для Windows крос-компілюються з Linux за допомогою `cargo xwin build --release --target x86_64-pc-windows-msvc -p solidcraft`.

<a id="web"></a>

## Вебверсія

Цей самий застосунок працює і в браузері: [відкрити SolidCraft у вебі](../app/). Проєкти зберігаються у приватному файловому сховищі браузера, для якого потрібен HTTPS або localhost. Після першого відвідування він працює також і в офлайн-режимі.

Браузери, які підтримують встановлення вебзастосунків, додають пункт **Встановити застосунок…** (**Install app…**) до меню «Файл»: він встановлює SolidCraft як окрему програму з власним вікном та іконкою запуску, яка працює офлайн, як і сторінка. У Chrome, Edge та інших браузерах на базі Chromium з’являється стандартний запит браузера на встановлення, і щойно SolidCraft буде встановлено, цей пункт зникне. У Safari такого запиту немає, тому замість нього пункт меню показує кроки: «Поділитися › На початковий екран» (Share › Add to Home Screen) на iPhone та iPad, «Файл › Додати в Dock» (File › Add to Dock) на Mac (Safari 17 або новішої версії).

Ранні збірки для тестування, посилання, що відкривають проєкт, вбудовування на сторінку, самостійний хостинг за допомогою Docker та особливості роботи в браузерах описані в [довіднику зі встановлення та хостингу](install-reference.md#web-app).

## CLI

`solidcraft-cli` виконує ті самі команди без графічного вікна:

```sh
cargo run --release -p solidcraft-cli -- commands                       # every command, as JSON
cargo run --release -p solidcraft-cli -- run examples/bracket.json --out bracket.step
cargo run --release -p solidcraft-cli -- eval examples/bracket.json     # volume, area, faces…
cargo run --release -p solidcraft-cli -- snapshot examples/bracket.json --out bracket.png
cargo run --release -p solidcraft-cli -- exec solid.box '{"length": 20, "width": 10, "height": 5}'
cargo run --release -p solidcraft-cli -- run mechanism.json --in arm.sc  # with a motion.export_animation step: a GIF
```

Скрипт — це список команд:

```json
{"commands": [
  {"command": "sketch.create", "params": {"plane": "XY"}},
  {"command": "sketch.rectangle.two_point", "params": {"p0": [0, 0], "p1": [40, 30]}},
  {"command": "sketch.finish", "params": {}},
  {"command": "solid.extrude", "params": {"distance": 20}},
  {"command": "solid.fillet", "params": {"edges": [[0, 0, 10]], "radius": 3}}
]}
```

![Приклад кронштейна, відрендерений за допомогою solidcraft-cli snapshot](../generated/bracket.png)

Одиниці вимірювання — міліметри та градуси, якщо вираз не вказує інше (`"1 in"`, `"30 deg"`), а вісь Z спрямована вгору.

[Довідник із командного рядка](cli-reference.md) охоплює створення зображень за допомогою `snapshot`, коди завершення, якість сітки, налаштування параметрів для запуску, таймінги та перетворення проєкту на скрипт.
