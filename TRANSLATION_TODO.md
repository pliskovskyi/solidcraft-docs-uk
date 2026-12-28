# Стан перекладу

Цей посібник є українським перекладом офіційної англомовної документації SolidCraft. Оригінал англійською: https://docs.solidcraft.io/

Файлів у книзі (без SUMMARY.md): 44. Повністю перекладено: 31. Частково: 1. Ще не перекладено: 12.

SUMMARY.md (ліве меню) перекладено українською вручну.

## Як доперекладати

Англійські фрагменти лежать у translation-work/chunks/, готові українські — у translation-work/translated/. Відповідність фрагментів файлам — у translation-work/manifest.json. Фрагменти одного файлу склеюються через символ нового рядка у порядку номера: 
.join(chunks).

Коли всі фрагменти файлу перекладені, склейте їх і запишіть у src/<файл>. Для introduction.md збережіть верхній блок про те, що це український переклад, з посиланням на https://docs.solidcraft.io/.

Правила перекладу: не змінювати блоки коду, вміст інлайн-коду, шляхи, URL і цілі посилань; назви пунктів інтерфейсу перекладати українською і при першій згадці лишати англійський оригінал у дужках.

| Файл | Стан | Фрагменти | Не перекладені фрагменти |
|---|---|---|---|
| src/code-signing-policy.md | перекладено | 1/1 | — |
| src/dev/architecture.md | перекладено | 1/1 | — |
| src/dev/command-guides.md | перекладено | 1/1 | — |
| src/dev/commands.md | перекладено | 1/1 | — |
| src/dev/contributing.md | перекладено | 6/6 | — |
| src/dev/control-protocol.md | перекладено | 29/29 | — |
| src/dev/features.md | перекладено | 9/9 | — |
| src/dev/kernel.md | перекладено | 1/1 | — |
| src/dev/kicad-import.md | перекладено | 4/4 | — |
| src/dev/libraries.md | перекладено | 2/2 | — |
| src/dev/local-libraries.md | перекладено | 3/3 | — |
| src/dev/naming.md | перекладено | 2/2 | — |
| src/dev/oracle.md | перекладено | 4/4 | — |
| src/dev/plugins.md | перекладено | 5/5 | — |
| src/dev/schemas.md | перекладено | 3/3 | — |
| src/dev/step-import.md | перекладено | 6/6 | — |
| src/dev/testing.md | перекладено | 2/2 | — |
| src/dev/ui-kit.md | перекладено | 16/16 | — |
| src/guide/agent-chat.md | перекладено | 9/9 | — |
| src/guide/assemblies.md | перекладено | 12/12 | — |
| src/guide/cli-reference.md | перекладено | 2/2 | — |
| src/guide/design-approach.md | перекладено | 1/1 | — |
| src/guide/equation-curves.md | перекладено | 2/2 | — |
| src/guide/features.md | перекладено | 10/10 | — |
| src/guide/files.md | перекладено | 11/11 | — |
| src/guide/getting-started.md | перекладено | 1/1 | — |
| src/guide/install-reference.md | перекладено | 3/3 | — |
| src/guide/local-models.md | перекладено | 1/1 | — |
| src/guide/managed-deployment.md | перекладено | 4/4 | — |
| src/guide/mcp.md | частково | 18/21 | guide__mcp.md.010, guide__mcp.md.011, guide__mcp.md.019 |
| src/guide/network-share.md | перекладено | 1/1 | — |
| src/guide/parameters.md | чекає перекладу | 0/3 | guide__parameters.md.000, guide__parameters.md.001, guide__parameters.md.002 |
| src/guide/plastic.md | перекладено | 1/1 | — |
| src/guide/sheet-metal.md | чекає перекладу | 0/8 | guide__sheet-metal.md.000, guide__sheet-metal.md.001, guide__sheet-metal.md.002, guide__sheet-metal.md.003, guide__sheet-metal.md.004, guide__sheet-metal.md.005, guide__sheet-metal.md.006, guide__sheet-metal.md.007 |
| src/guide/shortcuts.md | чекає перекладу | 0/2 | guide__shortcuts.md.000, guide__shortcuts.md.001 |
| src/guide/sketching.md | чекає перекладу | 0/9 | guide__sketching.md.000, guide__sketching.md.001, guide__sketching.md.002, guide__sketching.md.003, guide__sketching.md.004, guide__sketching.md.005, guide__sketching.md.006, guide__sketching.md.007, guide__sketching.md.008 |
| src/guide/timeline-2d.md | чекає перекладу | 0/2 | guide__timeline-2d.md.000, guide__timeline-2d.md.001 |
| src/guide/troubleshooting.md | чекає перекладу | 0/3 | guide__troubleshooting.md.000, guide__troubleshooting.md.001, guide__troubleshooting.md.002 |
| src/guide/ui-tour.md | чекає перекладу | 0/1 | guide__ui-tour.md.000 |
| src/guide/updates.md | чекає перекладу | 0/2 | guide__updates.md.000, guide__updates.md.001 |
| src/guide/window-reference.md | чекає перекладу | 0/7 | guide__window-reference.md.000, guide__window-reference.md.001, guide__window-reference.md.002, guide__window-reference.md.003, guide__window-reference.md.004, guide__window-reference.md.005, guide__window-reference.md.006 |
| src/introduction.md | чекає перекладу | 0/1 | introduction.md.000 |
| src/reference/commands.md | чекає перекладу | 0/245 | reference__commands.md.000, reference__commands.md.001, reference__commands.md.002, reference__commands.md.003, reference__commands.md.004, reference__commands.md.005, reference__commands.md.006, reference__commands.md.007, reference__commands.md.008, reference__commands.md.009, reference__commands.md.010, reference__commands.md.011, reference__commands.md.012, reference__commands.md.013, reference__commands.md.014, reference__commands.md.015, reference__commands.md.016, reference__commands.md.017, reference__commands.md.018, reference__commands.md.019, reference__commands.md.020, reference__commands.md.021, reference__commands.md.022, reference__commands.md.023, reference__commands.md.024, reference__commands.md.025, reference__commands.md.026, reference__commands.md.027, reference__commands.md.028, reference__commands.md.029, reference__commands.md.030, reference__commands.md.031, reference__commands.md.032, reference__commands.md.033, reference__commands.md.034, reference__commands.md.035, reference__commands.md.036, reference__commands.md.037, reference__commands.md.038, reference__commands.md.039, reference__commands.md.040, reference__commands.md.041, reference__commands.md.042, reference__commands.md.043, reference__commands.md.044, reference__commands.md.045, reference__commands.md.046, reference__commands.md.047, reference__commands.md.048, reference__commands.md.049, reference__commands.md.050, reference__commands.md.051, reference__commands.md.052, reference__commands.md.053, reference__commands.md.054, reference__commands.md.055, reference__commands.md.056, reference__commands.md.057, reference__commands.md.058, reference__commands.md.059, reference__commands.md.060, reference__commands.md.061, reference__commands.md.062, reference__commands.md.063, reference__commands.md.064, reference__commands.md.065, reference__commands.md.066, reference__commands.md.067, reference__commands.md.068, reference__commands.md.069, reference__commands.md.070, reference__commands.md.071, reference__commands.md.072, reference__commands.md.073, reference__commands.md.074, reference__commands.md.075, reference__commands.md.076, reference__commands.md.077, reference__commands.md.078, reference__commands.md.079, reference__commands.md.080, reference__commands.md.081, reference__commands.md.082, reference__commands.md.083, reference__commands.md.084, reference__commands.md.085, reference__commands.md.086, reference__commands.md.087, reference__commands.md.088, reference__commands.md.089, reference__commands.md.090, reference__commands.md.091, reference__commands.md.092, reference__commands.md.093, reference__commands.md.094, reference__commands.md.095, reference__commands.md.096, reference__commands.md.097, reference__commands.md.098, reference__commands.md.099, reference__commands.md.100, reference__commands.md.101, reference__commands.md.102, reference__commands.md.103, reference__commands.md.104, reference__commands.md.105, reference__commands.md.106, reference__commands.md.107, reference__commands.md.108, reference__commands.md.109, reference__commands.md.110, reference__commands.md.111, reference__commands.md.112, reference__commands.md.113, reference__commands.md.114, reference__commands.md.115, reference__commands.md.116, reference__commands.md.117, reference__commands.md.118, reference__commands.md.119, reference__commands.md.120, reference__commands.md.121, reference__commands.md.122, reference__commands.md.123, reference__commands.md.124, reference__commands.md.125, reference__commands.md.126, reference__commands.md.127, reference__commands.md.128, reference__commands.md.129, reference__commands.md.130, reference__commands.md.131, reference__commands.md.132, reference__commands.md.133, reference__commands.md.134, reference__commands.md.135, reference__commands.md.136, reference__commands.md.137, reference__commands.md.138, reference__commands.md.139, reference__commands.md.140, reference__commands.md.141, reference__commands.md.142, reference__commands.md.143, reference__commands.md.144, reference__commands.md.145, reference__commands.md.146, reference__commands.md.147, reference__commands.md.148, reference__commands.md.149, reference__commands.md.150, reference__commands.md.151, reference__commands.md.152, reference__commands.md.153, reference__commands.md.154, reference__commands.md.155, reference__commands.md.156, reference__commands.md.157, reference__commands.md.158, reference__commands.md.159, reference__commands.md.160, reference__commands.md.161, reference__commands.md.162, reference__commands.md.163, reference__commands.md.164, reference__commands.md.165, reference__commands.md.166, reference__commands.md.167, reference__commands.md.168, reference__commands.md.169, reference__commands.md.170, reference__commands.md.171, reference__commands.md.172, reference__commands.md.173, reference__commands.md.174, reference__commands.md.175, reference__commands.md.176, reference__commands.md.177, reference__commands.md.178, reference__commands.md.179, reference__commands.md.180, reference__commands.md.181, reference__commands.md.182, reference__commands.md.183, reference__commands.md.184, reference__commands.md.185, reference__commands.md.186, reference__commands.md.187, reference__commands.md.188, reference__commands.md.189, reference__commands.md.190, reference__commands.md.191, reference__commands.md.192, reference__commands.md.193, reference__commands.md.194, reference__commands.md.195, reference__commands.md.196, reference__commands.md.197, reference__commands.md.198, reference__commands.md.199, reference__commands.md.200, reference__commands.md.201, reference__commands.md.202, reference__commands.md.203, reference__commands.md.204, reference__commands.md.205, reference__commands.md.206, reference__commands.md.207, reference__commands.md.208, reference__commands.md.209, reference__commands.md.210, reference__commands.md.211, reference__commands.md.212, reference__commands.md.213, reference__commands.md.214, reference__commands.md.215, reference__commands.md.216, reference__commands.md.217, reference__commands.md.218, reference__commands.md.219, reference__commands.md.220, reference__commands.md.221, reference__commands.md.222, reference__commands.md.223, reference__commands.md.224, reference__commands.md.225, reference__commands.md.226, reference__commands.md.227, reference__commands.md.228, reference__commands.md.229, reference__commands.md.230, reference__commands.md.231, reference__commands.md.232, reference__commands.md.233, reference__commands.md.234, reference__commands.md.235, reference__commands.md.236, reference__commands.md.237, reference__commands.md.238, reference__commands.md.239, reference__commands.md.240, reference__commands.md.241, reference__commands.md.242, reference__commands.md.243, reference__commands.md.244 |
| src/reference/glossary.md | чекає перекладу | 0/11 | reference__glossary.md.000, reference__glossary.md.001, reference__glossary.md.002, reference__glossary.md.003, reference__glossary.md.004, reference__glossary.md.005, reference__glossary.md.006, reference__glossary.md.007, reference__glossary.md.008, reference__glossary.md.009, reference__glossary.md.010 |
| src/SUMMARY.md | перекладено | — | — |
