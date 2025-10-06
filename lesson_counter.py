def count_lesson(lesson_text):
    sentences = lesson_text.split('.')
    words = lesson_text.split()
    return len(sentences), len(words)

if __name__ == "__main__":
    lessson = input ("enter you leesson text:")
    num_sentences, num_words = count_lesson(lessson)
    print (f"Number of sentences: {num_sentences}")
    print (f"Number of words: {num_words}")
    
def summarize_lesson(lesson_text, num_sentences=2):
    sentences = lesson_text.split('. ')
    return '. '.join(sentences[:num_sentences])
