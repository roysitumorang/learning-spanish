# Learning Spanish 🇲🇽 (Mexican & California Spanish)

A practical Spanish course from zero to intermediate. It teaches **Mexican Spanish**, the variety you will hear most in California, and then the slang, Spanglish and *caló* used by Mexican and Mexican-American communities there.

## Lessons

| # | Lesson | You will be able to |
|---|---|---|
| 1 | [Pronunciation](lessons/01-pronunciation.md) | Read any Spanish word aloud correctly |
| 2 | [Greetings and survival phrases](lessons/02-greetings.md) | Meet people, be polite, ask for help |
| 3 | [Nouns, articles, adjectives](lessons/03-nouns-adjectives.md) | Describe people and things |
| 4 | [Present tense](lessons/04-present-tense.md) | Talk about daily life, likes and plans |
| 5 | [Questions, numbers, time](lessons/05-questions-numbers-time.md) | Ask for information, prices and times |
| 6 | [Everyday situations](lessons/06-everyday-situations.md) | Order food, shop, get around, talk about work |
| 7 | [Past tenses](lessons/07-past-tenses.md) | Tell a story |
| 8 | [Pronouns, commands, future](lessons/08-pronouns-commands-future.md) | Give instructions, talk about what's next |
| 9 | [Subjunctive](lessons/09-subjunctive.md) | Express wishes, doubts and emotions |
| 10 | [Mexican Spanish](lessons/10-mexican-spanish.md) | Sound Mexican rather than like a textbook |
| 11 | [California slang, Spanglish and caló](lessons/11-california-slang.md) | Follow real conversations in California |
| 12 | [Dialogues](lessons/12-dialogues.md) | Put it all together |

Flashcards: [`flashcards/spanish.csv`](flashcards/spanish.csv), ready to import into Anki.

## How to study

30 minutes a day beats 4 hours on Sunday.

1. **10 min:** review flashcards.
2. **15 min:** study part of a lesson, reading *every* Spanish example aloud.
3. **5 min:** write or say three sentences about your own day.

| Weeks | Lessons | Goal |
|---|---|---|
| 1–2 | 1–2 | Introduce yourself without notes |
| 3–5 | 3–5 | Describe your day in the present tense |
| 6–7 | 6 | Order a full meal in Spanish |
| 8–10 | 7–8 | Tell someone what you did last weekend |
| 11–12 | 9–10 | Follow a slow Mexican video with Spanish subtitles |
| 13+ | 11–12 | Follow casual conversation |

You can read lessons 10–11 early for fun, but **learn to understand slang before you use it**.

## Slang safety labels

| Label | Meaning |
|---|---|
| 🟢 | Safe with almost anyone |
| 🟡 | Informal: friends only, not your boss or someone's grandmother |
| 🔴 | Vulgar, insulting or risky. Learn to recognize it; don't say it |

## Flashcards in Anki

1. In Anki choose **File → Import** and pick `flashcards/spanish.csv`.
2. The fields are Spanish, English, Note and Tags.

The cards come from the vocabulary tables in the lessons. After editing a lesson, rebuild them:

```sh
python3 tools/build_flashcards.py
```

## Sources

The grammar is standard Spanish. The California material draws on general knowledge of Mexican and Chicano Spanish, plus these references:

- [Se Habla Angelino](https://www.international.ucla.edu/cnes/article/87275): interview with UCLA linguist Claudia Parodi about Los Angeles Spanish
- [Los Angeles Vernacular Spanish](https://benjamins.com/catalog/ihll.8.03par), Parodi and Guerrero
- [A Los Angeles Flavor of Spanish](https://escholarship.org/uc/item/4nf1v6cm), Armando Guerrero Jr. (loanwords such as *troca* and *marqueta*)
- [Caló (Chicano)](https://en.wikipedia.org/wiki/Cal%C3%B3_(Chicano)), Wikipedia
- [Chicano slang](https://www.lingoda.com/blog/en/chicano-slang/), Lingoda
- [No sabo kids](https://www.nbcnews.com/news/amp/rcna105170), NBC News

Slang changes by city, age and family. If a native speaker disagrees with this guide, believe the native speaker, and please open an issue.
