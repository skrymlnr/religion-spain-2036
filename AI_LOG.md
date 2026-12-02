# AI-use log

**Name:** Serhii Kryzhanivskyi
**Assignment:** "Religion in Europe, 2036" (individual), Spain
**Date:** 2026-12-(01-02)

Filled per the course AI-log template. One continuous chat, so item 2 lists every prompt in order.

## 1. Tool / tier / date

Claude (chat interface, web/app), model Claude Sonnet 5.5, plan: Free. 2026-12-02. No other AI tool was used.

## 2. Exact prompts used (verbatim, in order)

1. "Привіт. Допоможи, будь ласка, по цьому завданню. Поясни, як будемо виконувати та можемо приступати до самого процесу:

HOMEWORK: "Religion in Europe, 2036" (individual)

Question: what will religion in Europe look like in 2036 — who will believe, who will belong, and who will practise?

Data: the joint EVS/WVS file (free after registering with GESIS or WVSA). Choose one European country other than Poland with at least three survey waves.

What you build:
1. A small system (code or notebook) that calculates believing, belonging and practice by birth cohort and by wave.
2. A forecast of each of the three dimensions to 2036, with a range (not a single number).
3. A self-test: use your system to "predict" a past wave you already have (a back-cast) and show how close it gets.
4. A one-page scenario for a general reader: what religion in your country will look like in 2036, and why.
5. YOUR OWN FORECAST — AT THE END. After you have finished the analysis, write in your own words your forecast for 2036 for the three dimensions (believing, belonging, practice): 5–7 lines, with your reasons. Save it as MY_FORECAST.md and commit it to your repository as your last step.

AI-use log (required), with four elements:
- tool, tier and date;
- your exact prompts, verbatim;
- what you did with the AI's output, and why;
- at least one claim checked against a named source.
The free version of Gemini is sufficient."
2. "Окей, Іспанія звучить цікаво через різку зміну, хотів би розібратися. Де мені можна знайти потрібний тобі датасет"
3. "[uploaded 2 screenshots of the GESIS download page] Це ж ці файли, правильно? Яка спекцифікація нам краще підійде"
4. "[uploaded ZA7503_cdb_erratum_E181A.xlsx, ZA7503_cdb.pdf, ZA7503_v3-0-0_dta.zip] Вибачай, з кодом не вмію працювати, тому це теж буде твоя робота. Я лише буду перевіряти та моніторити по правильному напрямку. Я завантажив усі файли, які ти згадав. Підкажи, чи достатньо для роботи і чи можемо переходити до наступних етапів?"
5. "MY_FORECAST.md напишу, це не проблема. АІ-лог ми разом сформуємо в кінці, я тобі надішлю зразок і ти додасиш все необхідне, тут теж норм. Що хотів одразу запитати: трьох показників буде достатньо для нашої роботи?"
6. "Плюс, тоді давай, працюємо"
7. "Підкажи детальніше, де можу знайти таблицю? Хочу зробити якісніше"
8. "[uploaded screenshot of the UN WPP download page] Ну, сторінка дата центру не працює, тому працюємо з завантаженнями. Але тут багато всього. Конкретно нам що потрібно?"
9. "[uploaded screenshot of the WPP file list] З того, що ти сказав, є тільки один. Він підійде?"
10. "[uploaded WPP2024_POP_F01_1_POPULATION_SINGLE_AGE_BOTH_SEXES.xlsx, no text]"
11. "Да, ніби все ок, мені подобається, можеш починати"
12. "Зачекай, поки хотів би декілька моментів уточнити:

1. Звідки ти взяв відсоткові відношення нахилу у трьох сценаріях? Поясни детальніше, будь ласка
2. Що таке bootstrap
3. Що означає діапазон сценаріїв
4. Чи все-таки працюють наші розрахунки. Можливо я тебе неправильно зрозумів, але з результатів самоперевірки складається враження, що насправді це досить нереалістично і навіть неправильно"
13. "Ну, чому ж. Насправді він тоді буде і більш точним, адже він не буде містити передчасних висновків. Якщо я тебе правильно зрозумів, то цей варіант для нас буде краще не лише з точки зору чесності, але й загалом правильності. Чи правильно я зрозумів, що зараз в нас більш чітка цифра в результатах, але вона має менше обґрунтування і реалістичності? Якщо так - робимо розширення, яке ти запропонував в кінці і будемо мати більш якісні дані"
14. "[uploaded AI-Use-Log_14_09.pdf] Приклад логу я прикріпив. В ньому вкажи усі необхідні дані, всю історію промтів цього чату і т.д. Якщо потрібно щось ще від мене, то запитай і я відпишу тобі по цьому. Ну і загалом все інше можеш фіналізувати, будемо закінчувати)"
15. Поясни тепер покроково, будь ласка, як мені додати це в гіт, якщо в мене вже є там аккаунт? 
HOW TO SUBMIT — IMPORTANT, please follow exactly:
1. Create your OWN GitHub repository (personal, not your group's). Make it public so that I can open it without an invitation.
2. Put everything in it: the code/notebook, the results (tables and charts), the one-page scenario, MY_FORECAST.md, and the AI-use log (for example, as AI_log.md).
16. Назви кожен з фалйів до якого пункту: What you build:
1. A small system (code or notebook) that calculates believing, belonging and practice by birth cohort and by wave.
2. A forecast of each of the three dimensions to 2036, with a range (not a single number).
3. A self-test: use your system to "predict" a past wave you already have (a back-cast) and show how close it gets.
4. A one-page scenario for a general reader: what religion in your country will look like in 2036, and why.
5. YOUR OWN FORECAST — AT THE END. After you have finished the analysis, write in your own words your forecast for 2036 for the three dimensions (believing, belonging, practice): 5–7 lines, with your reasons. Save it as MY_FORECAST.md and commit it to your repository as your last step.

## 3. What I did with the output

This was iterative; I did not take the first answer at each step.

- **The code is entirely AI-written.** I told the AI at the start that I do not program (prompt 4), so I monitored direction and results rather than reviewing the code line by line. I asked for explanations whenever a result or a choice was unclear (prompt 12).
- **Country and data.** The AI suggested the Netherlands or Spain; I chose Spain because of its sharp generational change (prompt 2). I confirmed with screenshots which GESIS file was the right one (prompt 3) and uploaded the Stata (.dta) version and the codebook.
- **Variables.** The AI's first table of variable codes was marked "to be checked in the codebook". After checking, the AI itself changed its own advice: belonging is measured with `F024` instead of `F025` (because of a large "Other" code in 2008 and 2017), and practice with attendance codes 1-3 (code 4 is worded differently across waves). I accepted both changes. I accepted `F050` for believing and added `F063` (importance of God) as a robustness check only (prompt 6, "Плюс").
- **Population data.** When the UN Data Portal did not work for me, I told the AI and sent screenshots; it redirected me to the "Single Age - Both Sexes" download file, which I downloaded (prompts 8-10). The AI then checked that the file had both estimates and projections.
- **Challenged the self-test.** After the first results I questioned the scenario percentages, the bootstrap, and whether the calculations were realistic (prompt 12). The AI admitted that the scenario multipliers (1.00 / 0.75 / 0.50 etc.) are its own judgement, not estimates from data, that only 1 of 6 back-casts fell inside the range, and that the ranges were too narrow. I decided to **widen the ranges by the size of the model's own back-cast errors** rather than keep a sharper but less honest forecast (prompt 13).
- **Errors the AI found and disclosed in its own work.** (a) A bug: the slowdown of scenarios B and C was applied to the whole period since 1981 instead of only the future; it was fixed and everything re-run. (b) A "jump-off correction" (starting the forecast from the observed 2017 level) was added after the first back-cast and did not reduce the average error (4.1 to 4.6 percentage points); I kept it because the forecast should start from the observed level, and this is stated in the README and the notebook.
- **Scenario page and README.** Drafted by the AI in English from the results. I can say that i agree with the results. After checking the numbers in the forecast and comparing them with the README table, I didn't find any major problems. The results also make sense to me, so I didn't feel the need to change anything. So i think that they can stay as they are now.
- **MY_FORECAST.md** is written by me, in my own words, after the analysis and without AI help; it is the last commit. 

## 4. Claims checked against a named source

**Claim 1 (variable codes).** The AI named `F024` (belonging), `F025` (denomination), `F028` (attendance), `F050` (belief in God), `F063` (importance of God), `X002` (birth year), `S020` (survey year) as the relevant variables and said the coding "must be checked in the codebook".
**Source checked:** GESIS codebook `ZA7503_cdb.pdf` (EVS/WVS Integrated Trend File 1981-2017, v3.0.0), variable index: `F024` "Belong to religious denomination" p. 475, `F025` "Religious denomination (major groups)" p. 476, `F028` "How often do you attend religious services" p. 491, `F050` "Believe in: God" p. 512.
**Result:** Confirmed that the variables exist and measure what the AI said, **but** the AI's first choice for belonging (`F025`) was not suitable, so it was replaced by `F024`. 

**Claim 2 (number of waves for Spain).** The AI stated from memory that Spain has five waves (1981, 1990, 1999, 2008, 2017).
**Source checked:** the data file itself (`ZA7503_v3-0-0.dta`, country code 724).
**Result:** Confirmed: 2,303 / 2,637 / 1,200 / 1,500 / 1,209 respondents, 8,849 in total.

**Claim 3 (latest population projection).** The AI said UN WPP 2024 is the latest revision and that the next one is expected in July 2027.
**Source checked:** UN DESA Population Division, World Population Prospects pages (web search during the chat).
**Result:** Confirmed that WPP 2024 is the current revision at the time of writing.
