# Library FAQ chatbot

Ask about borrowing, renewals, reservations, membership, opening hours, Wi-Fi, printing or study rooms. The 12 policies in [faqs.json](faqs.json) belong to a fictional library. Edit that file to adapt the bot to an actual help desk.

## Run locally

With Python 3.12, run:

```sh
python -m pip install -r requirements.txt
python app.py
```

Open [the library help desk](http://127.0.0.1:8012). Try **Could I extend my loan?** The bot explains the renewal period and what happens if another reader has placed a hold. After setup, the chatbot runs offline.

## Retrieval and checks

The bot normalizes and tokenizes each question, then compares word and character TF-IDF vectors with the FAQ questions and their aliases. It combines cosine similarities, takes the strongest example for each FAQ and returns the corresponding curated answer. A weak score triggers a fallback. Close matches prompt the reader to choose between two questions.

Run `python evaluate.py` to check 12 paraphrases and three out-of-topic requests. These are regression examples for this collection. Recheck the thresholds with real visitor queries when changing the FAQ set.
