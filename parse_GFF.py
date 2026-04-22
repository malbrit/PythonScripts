#!/usr/bin/env python3

import argparse
import gff_functions

###
def get_args():
    ###
    #
    parser = argparse.ArgumentParser(description="Get feautre sequences from a GFF file and corresponding genome file")

    #
    parser.add_argument("fasta", help="Name of genome in fasta format", type=str)
    parser.add_argument("gff3", help="Name of GFF3 file", type=str)

    #
    args = parser.parse_args()
    return args



def main():
    genome_sequence = gff_functions.read_fasta()
    print(genome_sequence)
    gff_functions.read_gff()
    gff_functions.write_output() 

###------calling 
args = get_args()

# is it main(), or is this a module being called by something else?
if __name__ =='__main__':
    main()