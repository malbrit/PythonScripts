#!/usr/bin/env python3

import csv

def read_fasta(fasta_file):
    genome_sequence = ''
    with open("../data/covid_genome/covid.fasta", "r") as cfasta:
        for line in cfasta:
            if line.startswith('>'):
                continue
            else:
                genome_sequence += line.strip()
    return(genome_sequence)
       
def read_gff():
    print("made it to read gff")
    features = []
    genome_sequence = []
    with open("../data/covid_genome/covid_genes.gff3") as covidgff:
        for line in covidgff:

            parts = line.strip().split("\t")

            if len(parts) < 9:
                continue

            start = int(parts[3])
            end = int(parts[4])
            attributes = parts[8]

            #extract ID
            seq_id = None
            for attr in attributes.split(";"):
                if attr.startswith("ID="):
                    seq_id = attr.replace("ID=", "")
                    break

            sequence = genome_sequence[start - 1:end]

            if seq_id:
                features.append((seq_id, sequence))

    return features


def write_output():
    #print("made it to read write_output")
    features = []
    output_file = []
    with open(output_file, "w") as f:
        for seq_id, sequence in features:
            f.write(f">{seq_id}\n")
