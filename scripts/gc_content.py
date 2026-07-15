def gc_content(sequence):
    sequence = sequence.upper()
    gc = sequence.count("G") + sequence.count("C")
    return (gc / len(sequence)) * 100

dna = "ATGCGATCGATCGATCGCTA"

print("DNA Sequence:", dna)
print("GC Content: {:.2f}%".format(gc_content(dna)))