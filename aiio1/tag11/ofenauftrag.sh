#!/bin/bash
#SBATCH --job-name=brezeln
#SBATCH --partition=backen
#SBATCH --gres=gpu:h100:2
#SBATCH --time=2
#SBATCH --output=%x-%j.out
# Ofenauftrag: belegt zwei Öfen (GPUs) für eine Minute und meldet, welche es bekam
echo "Auftrag $SLURM_JOB_ID läuft auf $(hostname)"
echo "Zugeteilte Öfen: CUDA_VISIBLE_DEVICES=$CUDA_VISIBLE_DEVICES"
echo "Kerne: $SLURM_CPUS_ON_NODE, Speicher je Kern: $SLURM_MEM_PER_CPU MB"
sleep 60
echo "Auftrag $SLURM_JOB_ID fertig"
