<a id="installing-and-hosting-reference"></a>

# Довідник зі встановлення та хостингу

На цій сторінці зібрано деталі, які не увійшли до розділу [Початок роботи](getting-started.md): параметри інсталятора, примітки щодо оновлення для кожної системи, збірки та посилання вебзастосунку, самостійний хостинг та особливості роботи в браузерах.

## Windows

Оновлення зберігає ваш вибір: інсталятор та власна кнопка SolidCraft «Встановити» (**Install**) оновлюють встановлення для всіх користувачів саме для всіх користувачів, а встановлення лише для вас — лише для вас. Обидва варіанти можуть бути на одному комп'ютері; кожен з них оновлюється та видаляється окремо, і поки присутні обидва, ваші власні файли `.sc` та посилання `solidcraft://` відкриватимуть копію, встановлену лише для вас.

Тихе встановлення для скриптів та інструментів розгортання:

```bat
:: For all users (run as administrator), as before
msiexec /i solidcraft-windows-x64.msi /qn
:: Just for me, no administrator
msiexec /i solidcraft-windows-x64.msi ALLUSERS=2 MSIINSTALLPERUSER=1 /qn
:: Uninstall an install just for me
msiexec /x solidcraft-windows-x64.msi ALLUSERS=2 MSIINSTALLPERUSER=1 /qn
```

Для тихого оновлення встановлення «лише для вас» потрібні ті самі дві властивості. Без них тихе встановлення застосовується для всіх користувачів, як це було завжди. Одну версію можна встановити для конкретної особи лише одним способом: щоб змінити його, спочатку видаліть програму або встановіть новішу версію іншим способом. Windows Server дозволяє запускати інсталятори лише адміністраторам, якщо політика `DisableMsi` не дозволяє інше, тому там для варіанта «лише для мене» потрібно встановити значення цієї політики на 0.

## macOS

З термінала зніміть прапорець карантину з копії, яку блокує macOS, замість того, щоб використовувати кнопку «Відкрити все одно» (**Open Anyway**):

```sh
xattr -dr com.apple.quarantine /Applications/SolidCraft.app
```

Під час оновлення зі збірки, випущеної під попередньою назвою продукту, дотримуйтесь [приміток щодо оновлення для macOS](https://github.com/tangency-labs/solidcraft/blob/main/docs/compatibility.md#macos), щоб замінити її, а не встановити другу копію.

Порада: для зручності роботи в командному рядку створіть символьне посилання на виконуваний файл у вашому каталозі `usr/local/bin` або іншому місці, вказаному у вашій змінній `PATH`.

```
sudo ln -s /Applications/SolidCraft.app/Contents/MacOS/SolidCraft /usr/local/bin/SolidCraft
sudo ln -s /Applications/SolidCraft.app/Contents/MacOS/solidcraft-cli /usr/local/bin/solidcraft-cli
```
`SolidCraft` та `solidcraft-cli` тепер працюватимуть у терміналі як рідні команди.

## Linux AppImage

Під час першого відкриття AppImage додає пункт меню та піктограми в каталог `~/.local/share` (`applications/io.tangencylabs.solidcraft.desktop`, `icons/hicolor`), щоб на робочому столі відображалися правильна назва та піктограма. Він нічого не додає, якщо [appimaged](https://github.com/probonopd/go-appimage) вже створив запис для файлу, або якщо його запустив лаунчер, як-от Gear Lever чи AppImageLauncher (і видаляє запис, який SolidCraft додав раніше). Щоб вимкнути це назавжди, створіть порожній файл `~/.local/share/solidcraft/no-desktop-integration` або запустіть AppImage зі змінною `SOLIDCRAFT_NO_DESKTOP_INTEGRATION=1`.

Якщо AppImage не запускається і виводить повідомлення FUSE, після якого йде `execv error: No such file or directory`, це означає, що його перехоплює AppImageLauncher 2.x: він не може запускати AppImage, побудовані на статичному середовищі виконання (static runtime), яким є SolidCraft. Оновіть AppImageLauncher до версії 3.0 (поки що доступні лише бета-версії; працює 3.0.0-beta-3 або новіша) або видаліть його.

<a id="linux-apt-repository"></a>

## Репозиторій apt для Linux

Файл `.deb`, який ви встановили вручну, є тим самим пакунком: після виконання цих кроків apt оновлюватиме його.

Гілка `stable` містить релізи. Щоб отримувати також попередні випуски (pre-releases), до того як вони стануть повноцінними релізами, використовуйте `beta` замість `stable` у файлі `/etc/apt/sources.list.d/solidcraft.list`; у `beta` також потрапляє кожен реліз, тому вона ніколи не відстає. Попередні версії залишаються в репозиторії: команда `apt list -a solidcraft` показує їхній список, а `sudo apt install solidcraft=<version>` встановлює потрібну.

Репозиторій підписано ключем `351D F6E7 4FC0 7720 4207 6E3C FD26 3F95 FCB8 C01A` (його показує команда `gpg --show-keys /usr/share/keyrings/solidcraft.gpg`). Щоб видалити репозиторій: `sudo rm /etc/apt/sources.list.d/solidcraft.list /usr/share/keyrings/solidcraft.gpg`.

## Linux Flatpak

Віддалений репозиторій (remote) SolidCraft, доданий до переїзду проєкту на `docs.solidcraft.io` (з `bherbruck.github.io`), більше не знаходить оновлень. Спрямуйте його на нову адресу, а потім оновіть: `flatpak remote-modify --user --url=https://docs.solidcraft.io/flatpak/repo/ solidcraft` та `flatpak update --user`.

У попередніх релізах використовувався ідентифікатор застосунку `ai.storyteller.solidcraft`. Якщо ви встановили його з віддаленого репозиторію SolidCraft, команда `flatpak update --user` повідомить, що його життєвий цикл завершено (end-of-life), і запропонує замінити його на `io.tangencylabs.solidcraft`; погодьтеся, і ваші налаштування та автозбереження перенесуться разом із ним. Якщо ви встановлювали бандл `.flatpak`, встановіть новий бандл, запустіть його один раз (він скопіює ваші налаштування), а потім виконайте `flatpak uninstall --user ai.storyteller.solidcraft` (див. [примітки щодо сумісності](https://github.com/tangency-labs/solidcraft/blob/main/docs/compatibility.md#linux-app-id)).

Як альтернатива, завантажте файл `.flatpak` релізу для вашої архітектури та виконайте `flatpak install --user ./solidcraft-VERSION-linux-ARCH.flatpak`. Бандл містить адресу репозиторію середовища виконання Flathub; для встановлення все одно потрібен доступ до інтернету, щоб завантажити відсутні компоненти середовища виконання. Запускайте програму командою `flatpak run io.tangencylabs.solidcraft`, а не шукайте бінарний файл `solidcraft` у хост-системі. Файли, вибрані через діалоги відкриття/збереження, використовують десктопний портал вибору файлів (file-chooser portal); для шляхів у командному рядку поза текою Documents може знадобитися спеціальний додатковий дозвіл на доступ до файлової системи.

## Linux Snap

Прапорець `--dangerous` є обов'язковим для локального пакунка без підпису Snap Store. Такі встановлення не оновлюються автоматично. Перевіряйте наявність новіших пакунків на [сторінці релізів](https://github.com/tangency-labs/solidcraft/releases).

Після встановлення:

```sh
solidcraft                # or open SolidCraft from the app menu
solidcraft.cli --version  # the CLI, for scripts and `solidcraft.cli mcp`
```

Snap-пакунок може відкривати проєкти у вашій домашній теці (окрім прихованих тек) і, через діалог вибору файлів, у будь-якому іншому місці. Для USB-накопичувачів та інших змонтованих дисків виконайте один раз команду `sudo snap connect solidcraft:removable-media`.

<a id="web-app"></a>

## Вебзастосунок

Параметр `?sample` відкриває зразок деталі, а `?webgl` примусово вмикає WebGL2 там, де WebGPU відсутній або працює з помилками; браузер запам'ятовує це налаштування до використання `?webgpu`, і застосунок, встановлений з Chrome або Edge, також запускається з ним. Проєкти зберігаються у приватному файловому сховищі браузера, для якого потрібен HTTPS або localhost.

Вебзастосунок за адресою `/app/` — це завжди найновіший реліз. Також доступні ще дві збірки для раннього тестування: [реліз-кандидат](../app-rc/) (найновіший попередній випуск `-rc`; поки не вийде перший, відображатиметься сторінка з відповідним повідомленням) та [edge-збірка](../app-edge/) (поточна гілка `main`, яка перезбирається після кожної зміни). **Обидві можуть працювати нестабільно, і проєкт, збережений у них, може не відкритися в релізній версії.** Кожна з них зберігає свої проєкти, налаштування та копії для відновлення окремо від релізної, тому тестування однієї збірки ніколи не змінює дані, які бачить релізна, і між ними нічого не копіюється: щоб перенести проєкт, збережіть його у файл в одній версії та відкрийте цей файл в іншій. Пошуковим системам вказано ігнорувати обидві ці збірки.

Після першого відвідування вебзастосунок працює в автономному режимі (офлайн): браузер зберігає його копію. В онлайні під час кожного запуску завантажується остання опублікована збірка (браузер завантажує її один раз у разі зміни); в офлайні, коли мережа не відповідає протягом кількох секунд, або коли нову збірку неможливо завантажити повністю, запускається збережена копія (а завантаження продовжується для наступного запуску).

Браузери, які підтримують встановлення вебзастосунків, додають пункт «Встановити застосунок…» (**Install app…**) до меню «Файл» (**File**): він встановлює SolidCraft як застосунок із власним вікном та піктограмою запуску, який працює офлайн, як і сторінка. У Chrome, Edge та інших браузерах на базі Chromium з'являється запит браузера на встановлення, і щойно SolidCraft буде встановлено, цей пункт зникне. У Safari такого запиту немає, тому замість нього пункт показує кроки: «Поділитися» (**Share**) › «На початковий екран» (**Add to Home Screen**) на iPhone та iPad, «Файл» › «Додати в Dock» (**Add to Dock**) на Mac (Safari 17 або новішої версії).

Щоб зібрати його самостійно:

```sh
rustup target add wasm32-unknown-unknown
cd apps/solidcraft-web && trunk serve --release --no-autoreload
```

Для використання в офлайні потрібен прапорець `--no-autoreload`: функція live reload у Trunk змінює сторінку під час її обслуговування, тому вона більше не відповідає збірці, яку зберіг би браузер. Налагоджувальні збірки (`trunk serve`) ніколи не зберігають копію.

<a id="design-links-and-embeds"></a>

### Посилання на проєкти та вбудовування

Використовуйте `?open=<encoded HTTPS URL>`, щоб відкрити розміщений у мережі проєкт `.sc` як незбережену копію, включно з його стрічкою історії, обмеженнями та з'єднаннями. Кодуйте URL-адресу за допомогою `encodeURIComponent`, якщо вона містить параметри запиту. Хост має дозволяти CORS-запити з джерела (origin) застосунку. Завантаження, включно з переспрямованими URL-адресами, мають використовувати HTTPS або залишатися в межах власного джерела застосунку, а також не перевищувати ліміт розміру проєкту для Файл > Відкрити (**File > Open**). У разі невдалого завантаження або недійсного проєкту відображається помилка, а проєкт залишається порожнім.

Для самостійного хостингу (self-hosting) `?open=/dutchman/jobs/abc/part.sc` розв'язується відносно джерела сторінки, використовуючи її схему та порт, включно зі звичайним HTTP у локальній мережі (LAN). Повна URL-адреса з того самого джерела також приймається; інші абсолютні URL-адреси все ще вимагають HTTPS. Наприклад, відкрийте сервіс зворотного проксі в Compose, спрямувавши `/` на `solidcraft:8080`, а `/dutchman/` — на сервіс конвертера. Конвертер може посилатися на `/?open=/dutchman/jobs/abc/part.sc` без налаштування окремого джерела або CORS. Шляхи мають починатися з одного `/`; шляхи відносно протоколу (`//`), зворотні скісні риски, керівні символи та розкодовані сегменти `..` відхиляються. Переспрямування мають завершуватися на HTTPS або на власному джерелі сторінки. Режим вбудовування та Відкрити в SolidCraft (**Open in SolidCraft**) зберігають шлях.

Додайте `embed`, щоб показати вікно перегляду, стрічку історії, дерево браузера та елементи керування з'єднаннями без стрічки, файлових меню чи початкової сторінки:

```html
<iframe src="https://docs.solidcraft.io/app/?embed&open=https://example.org/arm.sc"
        width="960" height="540" title="Arm design"></iframe>
```

Вбудовані проєкти не зберігають моделі, налаштування чи копії для відновлення у сховищі браузера і не запитують підтвердження перед закриттям. **Open in SolidCraft** відкриває те саме посилання в повноцінному застосунку в новій вкладці. `?embed` без `open` зберігає звичайне компонування застосунку.

Натомість використовуйте `embed=editor` для сторінки, яка сама зберігає проєкти та дозволяє користувачам моделювати у фреймі. Для цього не потрібен `open`:

```html
<iframe src="https://docs.solidcraft.io/app/?embed=editor"
        width="1280" height="800" title="Modelling"></iframe>
```

Стрічка, дерево браузера, стрічка історії та властивості залишаються; панель застосунку та початкова сторінка — ні. Ctrl+N, Ctrl+O, Ctrl+S, Ctrl+W та Ctrl+, там нічого не роблять, оскільки вони належать сторінці; Ctrl+Z та Ctrl+Y, як і раніше, скасовують та повторюють дії. Як і з `embed`, нічого не зберігається у сховищі браузера: сторінка завантажує та вивантажує проєкт за допомогою методів керування `document.export` та `document.import`.

<a id="self-hosting-with-docker"></a>

### Самостійний хостинг за допомогою Docker

Вебзастосунок також доступний як образ контейнера, `ghcr.io/tangency-labs/solidcraft-web`, для Linux на архітектурах x86_64 та ARM64: `latest` — це останній реліз, `0.14.0` або `0.14` — конкретний реліз, `edge` — найновіша гілка `main`. Він обслуговує застосунок за допомогою nginx на порту 8080 і нічого не зберігає на сервері: проєкти залишаються в браузері кожного відвідувача.

```sh
docker run -d --name solidcraft -p 8080:8080 --restart unless-stopped ghcr.io/tangency-labs/solidcraft-web:latest
```

Або за допомогою Docker Compose, використовуючи
[`packaging/docker/compose.yaml`](https://github.com/tangency-labs/solidcraft/blob/main/packaging/docker/compose.yaml)
(`SOLIDCRAFT_PORT` вибирає інший порт):

```sh
docker compose -f packaging/docker/compose.yaml up -d      # start
docker compose -f packaging/docker/compose.yaml pull && docker compose -f packaging/docker/compose.yaml up -d   # update
docker compose -f packaging/docker/compose.yaml up -d --build   # build the image from your checkout instead
```

Потім відкрийте `http://localhost:8080/`. На іншій машині браузер зберігає проєкти лише через HTTPS, тому встановіть попереду зворотний проксі із сертифікатом (Caddy, Traefik, nginx); застосунок працює за будь-яким URL-шляхом, наприклад `https://example.com/cad/`. Щоб зібрати образ без Compose, з кореня репозиторію виконайте: `docker build -f packaging/docker/Dockerfile -t solidcraft-web .`

<a id="3d-mouse-in-the-browser"></a>

### 3D-миша в браузері

Вебзастосунок зчитує дані з 3Dconnexion SpaceMouse або SpaceNavigator через Gamepad API браузера, з тими самими перемикачами та швидкістю в Налаштування › Навігація (**Preferences › Navigation**), що й у десктопному застосунку. Edge та Chrome зчитують пристрій як є. Браузер показує геймпад сторінці лише після того, як його було там зрушено, тому якщо спочатку нічого не відбувається, один раз міцно натисніть на ковпачок. 3DxWare також перетворює рух ковпачка на масштабування коліщатком миші в браузерах; поки ковпачок рухається, вебзастосунок ігнорує коліщатко та зчитує сам ковпачок. Доки браузер не покаже ковпачок сторінці, це масштабування все ще проходить, тому перше натискання після відкриття сторінки може трохи змінити масштаб.

Firefox не відображає 3D-миші у списку пристроїв ([Mozilla bug 1226575](https://bugzilla.mozilla.org/show_bug.cgi?id=1226575)). У Windows він відображає віртуальний джойстик 3DxWare, який може передавати рухи ковпачка натомість. Збережіть це як `%APPDATA%\3Dconnexion\3DxWare\Cfg\Firefox.xml`, а потім перезапустіть Firefox (і 3DxWare, якщо ковпачок усе ще лише масштабує). Це змінює лише Firefox: у ньому 3DxWare надсилає шість осей ковпачка на джойстик замість коліщатка миші. Видаліть файл, щоб скасувати ці зміни.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<AppCfg Default="false" xmlns="" CfgFormatVersion="1.3" ThisFileVersion="1.1">
  <AppInfo>
    <Signature>
      <Name>STR_FIREFOX</Name>
      <ExecutableName>FIREFOX.EXE</ExecutableName>
      <Transport>KMJ</Transport>
    </Signature>
    <Options/>
  </AppInfo>
  <CfgProperties>
    <ID>ID_STR_FIREFOX</ID>
    <Name>STR_FIREFOX</Name>
    <InheritsFromID>ID_STR_FIREFOX</InheritsFromID>
  </CfgProperties>
  <Devices>
    <Device>
      <ID>ID_Standard_3D_Mouse</ID>
      <AxisBank>
        <Name>STR_DEFAULT_BANK</Name>
        <ID>Default</ID>
        <Axis><Enabled>true</Enabled><Input><ActionID>HIDMultiAxis_X</ActionID><Min>-512</Min><Max>511</Max><Deadband>0</Deadband></Input><Output><ActionID>HIDJoystick_X</ActionID></Output></Axis>
        <Axis><Enabled>true</Enabled><Input><ActionID>HIDMultiAxis_Y</ActionID><Min>-512</Min><Max>511</Max><Deadband>0</Deadband></Input><Output><ActionID>HIDJoystick_Y</ActionID></Output></Axis>
        <Axis><Enabled>true</Enabled><Input><ActionID>HIDMultiAxis_Z</ActionID><Min>-512</Min><Max>511</Max><Deadband>0</Deadband></Input><Output><ActionID>HIDJoystick_Z</ActionID></Output></Axis>
        <Axis><Enabled>true</Enabled><Input><ActionID>HIDMultiAxis_Rx</ActionID><Min>-512</Min><Max>511</Max><Deadband>0</Deadband></Input><Output><ActionID>HIDJoystick_Rx</ActionID></Output></Axis>
        <Axis><Enabled>true</Enabled><Input><ActionID>HIDMultiAxis_Ry</ActionID><Min>-512</Min><Max>511</Max><Deadband>0</Deadband></Input><Output><ActionID>HIDJoystick_Ry</ActionID></Output></Axis>
        <Axis><Enabled>true</Enabled><Input><ActionID>HIDMultiAxis_Rz</ActionID><Min>-512</Min><Max>511</Max><Deadband>0</Deadband></Input><Output><ActionID>HIDJoystick_Rz</ActionID></Output></Axis>
      </AxisBank>
    </Device>
  </Devices>
</AppCfg>
```

<a id="shiftright-click-in-firefox"></a>

### Shift+клацання правою кнопкою миші у Firefox

У Firefox утримання клавіші Shift під час клацання правою кнопкою миші відкриває власне меню Firefox (Зберегти зображення як… (**Save Image As…**), Дослідити (**Inspect**) тощо), і вебсторінка не може цьому запобігти. SolidCraft не відкриває власного меню під меню Firefox і повідомляє в рядку стану, що браузер перехопив клік. У Linux SolidCraft узагалі не бачить кліка: грань також не виділяється. Chrome, Edge та десктопний застосунок цьому не піддаються.

Жести, які це блокує у Firefox, і що використовувати натомість:

- **Shift+перетягування правою кнопкою** для прив'язки до найближчого стандартного або діагонального вигляду (усі пресети): клацніть вісь на панелі осей або перетягніть панель осей з утриманням Shift, що виконує прив'язку в такий самий спосіб.
- **Shift+перетягування правою кнопкою** для панорамування з **Tinkercad (Right orbit, Shift pan)**: перетягування середньою кнопкою також виконує панорамування.
- **Shift+перетягування правою кнопкою** для масштабування з **OpenSCAD (Left-drag orbit)**: Shift+перетягування середньою кнопкою або коліщатко також виконують масштабування.
- **Shift+Alt+перетягування правою кнопкою** для масштабування з **Alias (Shift+Alt mouse navigation)**: коліщатко також виконує масштабування.

Щоб Firefox передавав Shift+клацання правою кнопкою миші на сторінку, відкрийте `about:config`, знайдіть `dom.event.contextmenu.shift_suppresses_event` і встановіть для нього значення `false`. Це набуває чинності відразу, без перезапуску. Однак це стосується всіх вебсайтів: Shift+клацання правою кнопкою миші більше не обходитиме сторінки, які блокують клацання правою кнопкою. Firefox Sync не копіює це налаштування, тому встановлюйте його на кожному комп'ютері окремо. Повернення значення `true` скасовує цю зміну.

<a id="name-and-compatibility"></a>

## Назва та сумісність

Виконуваний файл десктопної версії — `solidcraft`, для CLI — `solidcraft-cli`, а проєкти зберігаються у форматі `.sc` (проєкти `.solidcraft` з попередніх випусків досі відкриваються, і команда «Зберегти» (**Save**) залишає їхню назву). Проєкти, налаштування та конфігурації зі збірок, випущених під попередньою назвою продукту, продовжують працювати (див. [примітки щодо сумісності](https://github.com/tangency-labs/solidcraft/blob/main/docs/compatibility.md)).

SolidCraft було перейменовано з попередньої робочої назви, і ця стара назва більше не використовується: програми `solidcraft` та `solidcraft-cli`, проєкти `.sc`, змінні оточення `SOLIDCRAFT_*`, папки налаштувань та MCP-сервер `solidcraft` — усі вони використовують поточну назву. Проєкти, збережені в попередніх збірках, досі відкриваються, незалежно від розширення їхнього файлу. Усі прошарки сумісності перелічені в [примітках щодо сумісності](https://github.com/tangency-labs/solidcraft/blob/main/docs/compatibility.md).

Використовуйте URL-адреси документації та вебзастосунку SolidCraft. GitHub перенаправляє посилання на перейменований репозиторій; URL-адреси Pages та Flatpak зі старою назвою не підтримуються як постійні псевдоніми.
