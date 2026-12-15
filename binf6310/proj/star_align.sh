#!/bin/bash

# Aligns the tumor RNA-seq FASTQs to GRCh38 with STAR two-pass mode using the
# IMAPR paper's Supplementary Table 1 parameters, producing a coordinate-sorted BAM.

#SBATCH -p courses
#SBATCH -t 8:00:00
#SBATCH -c 8
#SBATCH --mem 48G
#SBATCH --job-name STAR_align
#SBATCH -o star_output/logs/star_test_%j.out
#SBATCH -e star_output/logs/star_test_%j.err

set -euo pipefail

module load star/2.7.11b

DATA=/courses/BINF6310.202710/students/elliott.sp/proj/immunonx_data/RNAseq_Tumor
INDEX_DIR=/courses/BINF6310.202710/students/elliott.sp/proj/star_output/index_out
R1_L1=$DATA/RNAseq_Tumor_Lane1_R1.fastq.gz
R2_L1=$DATA/RNAseq_Tumor_Lane1_R2.fastq.gz
R1_L2=$DATA/RNAseq_Tumor_Lane2_R1.fastq.gz
R2_L2=$DATA/RNAseq_Tumor_Lane2_R2.fastq.gz
OUT_DIR=/courses/BINF6310.202710/students/elliott.sp/proj/star_output
SAMPLE=RNAseq_Tumor

mkdir -p "$OUT_DIR"
for f in "$R1_L1" "$R2_L1" "$R1_L2" "$R2_L2"; do
    [[ -s $f ]] || { echo "Missing or empty: $f" >&2; exit 1; }
done

# Extract the first 10,000 read pairs (40,000 lines each) as a quick test set.
# head closes the pipe early, so zcat gets SIGPIPE; pipefail is turned off for these two lines.
set +o pipefail
zcat "$R1_L1" | head -n 40000 | gzip > "$OUT_DIR/test_L1_R1.fastq.gz"
zcat "$R2_L1" | head -n 40000 | gzip > "$OUT_DIR/test_L1_R2.fastq.gz"
zcat "$R1_L2" | head -n 40000 | gzip > "$OUT_DIR/test_L2_R1.fastq.gz"
zcat "$R2_L2" | head -n 40000 | gzip > "$OUT_DIR/test_L2_R2.fastq.gz"
set -o pipefail
for f in "$OUT_DIR"/test_L{1,2}_R{1,2}.fastq.gz; do
    n=$(zcat "$f" | wc -l)
    [[ $n -eq 40000 ]] || { echo "Expected 40000 lines in $f, got $n" >&2; exit 1; }
done
echo "Extracted 10,000 read pairs"

# Align the test subset instead of the full files.
R1="$OUT_DIR/test_L1_R1.fastq.gz,$OUT_DIR/test_L2_R1.fastq.gz"
R2="$OUT_DIR/test_L1_R2.fastq.gz,$OUT_DIR/test_L2_R2.fastq.gz"

[[ -s $INDEX_DIR/SA ]] || { echo "No STAR index found in $INDEX_DIR" >&2; exit 1; }

# FASTQs are gzipped, so STAR reads them through zcat.
# Read group (--outSAMattrRGline) is required downstream by GATK/Mutect2.
STAR --runMode alignReads \
     --runThreadN "${SLURM_CPUS_PER_TASK}" \
     --genomeDir "$INDEX_DIR" \
     --readFilesIn "$R1" "$R2" \
     --readFilesCommand zcat \
     --outFileNamePrefix "$OUT_DIR/${SAMPLE}." \
     --outSAMtype BAM SortedByCoordinate \
     --outSAMattrRGline ID:"${SAMPLE}_L1" SM:"$SAMPLE" PL:ILLUMINA LB:"$SAMPLE" , \
                        ID:"${SAMPLE}_L2" SM:"$SAMPLE" PL:ILLUMINA LB:"$SAMPLE" \
     --twopassMode Basic \
     --alignIntronMax 1000000 \
     --alignIntronMin 20 \
     --alignMatesGapMax 1000000 \
     --alignSJDBoverhangMin 1 \
     --alignSJoverhangMin 8 \
     --alignSoftClipAtReferenceEnds Yes \
     --chimJunctionOverhangMin 15 \
     --chimMainSegmentMultNmax 1 \
     --chimOutJunctionFormat 1 \
     --chimSegmentMin 15 \
     --limitSjdbInsertNsj 1200000 \
     --outFilterIntronMotifs None \
     --outFilterMismatchNmax 999 \
     --outFilterMismatchNoverLmax 0.1 \
     --outFilterMultimapNmax 20 \
     --outFilterScoreMinOverLread 0.33 \
     --outSAMmapqUnique 60

# Index the BAM for downstream tools.
module load samtools/1.21
samtools index -@ "${SLURM_CPUS_PER_TASK}" "$OUT_DIR/${SAMPLE}.Aligned.sortedByCoord.out.bam"

