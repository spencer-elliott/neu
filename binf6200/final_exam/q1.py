# BINF6200
# Final Exam - Question 1
# By Spencer Elliott

# Function to identify all palindromic sequences of length 6 in a given DNA sequence
def find_palindromic_sequences(dna_sequence, length=6):
    # Adjust to upper case (handles mixed cases)
    dna_sequence = dna_sequence.upper()
    # Dictionary of bases and their complements
    complements = {"A": "T", "T": "A", "G": "C", "C": "G"}
    print("All palindromic sequences of length " + str(length) + " in the DNA sequence:")
    # Check each sub-sequence of length 6
    for i in range(len(dna_sequence) - length + 1):
        subseq = dna_sequence[i:i+length]
        # Find the reverse complement
        # Unexpected bases are not changed (ex. "N" -> "N")
        reverse_complement = "".join(complements.get(nuc, nuc) for nuc in reversed(subseq))
        # If the sub-sequence is a palindrome, print its information
        if reverse_complement == subseq:
            print("Position " + str(i+1) + ": " + subseq)
