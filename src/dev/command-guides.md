<a id="contributing-command-guides-and-resources"></a>

# Внесок у посібники з команд та ресурси

Довідник команд поєднує актуальний реєстр команд із перевіреними посібниками у форматі Markdown. Посібник відображається **всередині запису відповідної команди**, перед згорнутим синтаксисом автоматизації. Ви можете покращити один запис, не переписуючи весь посібник. Список довідника «Практичні посібники» (**Practical guides**) автоматично посилається на кожен доступний посібник; додавання посібника не вимагає редагування індексу або коду Rust.

<a id="add-or-improve-an-entry"></a>

## Додавання або покращення запису

1. Знайдіть команду в [довіднику](../reference/commands.md). Її ідентифікатор знаходиться в розділі «Деталі автоматизації» (**Automation details**).
2. Скопіюйте [шаблон посібника](https://github.com/tangency-labs/solidcraft/blob/main/docs/book/command-guide-template.md) у `docs/book/command-guides/<command-id>.md` або відредагуйте наявний файл. Наприклад, Видавлювання (**Extrude**) знаходиться у файлі `solid.extrude.md`.
3. Поясніть, що робить інструмент, що має існувати або бути вибрано спочатку, варіанти в діалоговому вікні у вигляді таблиці, короткий приклад, а також корисні поради (що варто і чого не варто робити). Використовуйте просту мову, а не копіюйте сирі параметри автоматизації.
4. Додайте пов'язані команди та будь-які перевірені ресурси спільноти, а потім створіть pull request. Зміни в документації перевіряються так само, як і код.

Не редагуйте згенерований файл `src/reference/commands.md`: перезбирання замінить його. Генератор відхиляє імена файлів посібників, якщо відповідна команда відсутня в реєстрі. Назви, групи, сполучення клавіш та параметри автоматизації й надалі беруться з цього реєстру; написані вручну пояснення залишаються доступними для незалежного редагування.

Використовуйте заголовки четвертого рівня (`####`) всередині запису, щоб команда залишалася батьківським розділом. Вказуйте шляхи до зображень і сторінок відносно **згенерованої сторінки довідника**, `docs/book/src/reference/commands.md`, а не до вхідного файлу посібника. Наприклад, `../generated/sheet-metal.png` та `../guide/sheet-metal.md`.

<a id="related-commands"></a>

## Пов'язані команди

Записуйте посилання на команду як `{{#command sheet.hem}}`. Генератор вставляє її поточну назву та посилається безпосередньо на цю команду. Невідомі або відсутні ідентифікатори команд і незавершені директиви призводять до помилки збирання книги, допомагаючи контриб'юторам виявляти неактуальні посилання. Звичайні посилання Markdown можуть вказувати на сторінки посібників або зовнішні ресурси.

<a id="community-resources"></a>

## Ресурси спільноти

Ви можете додати цілеспрямовану пораду, коротке демо, модель або ілюстративний знімок екрана до таблиці ресурсів запису. Поясніть, про що читач дізнається з кожного посилання; вкажіть інформацію про автора та ліцензію. Посилання проходять перевірку, а не збираються з інтернету автоматично. Ресурс не обов'язково має охоплювати всю команду.

Використовуйте оригінальні приклади SolidCraft або ресурси з відкритою ліцензією та дозволом на поширення. Не використовуйте проєкти, знімки екрана, тексти довідок або ілюстрації, витягнуті з комерційних CAD-продуктів, а також код під ліцензіями GPL/LGPL/AGPL. Віддавайте перевагу невеликим безпечним для публікації прикладам і видаляйте приватні проєкти, шляхи та інформацію про облікові записи з матеріалів.

Для нового файлового активу дотримуйтесь інструкцій у `assets/AGENTS.md` і додайте інформацію про авторство в новий файл `attribution/pending/<change>.md`. Відтворюваний рецепт у `docs/book/scripts/` може бути відрендерений збиральником книги; згенеровані зображення не потрапляють до Git. Наявні приклади демонструють як вбудовані зображення, так і посилання на ресурси.

<a id="preview-and-review"></a>

## Попередній перегляд та перевірка

Запустіть `cargo xtask book` зі встановленим mdBook, огляньте запис команди та її посилання, а також перевірте приклад у SolidCraft. Звірте необхідний вибір, одиниці вимірювання, значення за замовчуванням та обмеження з реалізацією. Покажіть рецензентам реальний знімок екрана відрендереного запису «до/після». Вимоги до якості репозиторію все ще застосовуються перед комітом.

<a id="copyable-template"></a>

## Шаблон для копіювання

````markdown
One sentence explaining what this command does and when someone would use it.

#### Before you start

- Explain the required body, sketch, region, edge, face or point in ordinary words.
- State whether a selection is required and what cannot be used instead.

#### Options

| Choice in the dialog | Meaning | Example or reason to choose it |
| --- | --- | --- |
| Replace with a real option | Explain the effect without copying parameter syntax. | A useful value with units. |

#### Try it

1. Start from a small reproducible design.
2. Name the selection, command, settings and expected visible result.

#### Tips and common mistakes

- **Do** explain a useful habit and its benefit.
- **Don't** describe an unsupported selection as if it worked.

#### Examples and community resources

Add only rows for resources you have checked. Replace placeholders before
submitting; do not publish an empty resource table.

| Kind | Resource and what it teaches | Author and licence |
| --- | --- | --- |
| Tip | Link to a focused explanation. | Credit and permission to reuse. |
| Demo | Link to a short recording or reproducible recipe. | Credit and licence. |
| Model | Link to an original SolidCraft design or an openly licensed model. | Credit and licence. |
| Screenshot | Link to or embed an actual SolidCraft result, with descriptive alternative text. | Credit and licence. |

#### See also

Use `{{#command solid.extrude}}` with a real related command's ID and explain
why it is related. The generator supplies its current label and a direct link.
````
