# BINF6200
# Final Exam - Question 2
# By Spencer Elliott

# Function to calculate codon usage for each of the three forward reading frames of a given DNA sequence
def calculate_codon_usage(dna_sequence):
    # Adjust to upper case (handles mixed cases)
    dna_sequence = dna_sequence.upper()
    # Iterate through the three reading frames
    for i in range(0,3):
        # For each frame, make a dictionary of codons and their frequency
        codons = {}
        for j in range(i,len(dna_sequence),3):
            codon = dna_sequence[j:j+3]
            # Codons must be length 3
            if len(codon) == 3:
                if codon in codons:
                    codons[codon] += 1
                else:
                    codons[codon] = 1
        # Print the result
        print("Frame " + str(i+1) + ": " + str(codons))
