from textblob import TextBlob

statement = "The show was so good!"

analysis = TextBlob(statement)

print(f"statement: {statement}")
print(f"Emotion score: {analysis.sentiment.polarity}"
