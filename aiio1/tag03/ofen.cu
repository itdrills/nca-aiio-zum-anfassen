// ofen.cu – fragt nach dem Ofen: welche CUDA-Version, welcher Treiber, wie viele GPUs?
#include <cstdio>
#include <cuda_runtime.h>

int main() {
    int laufzeit = 0;
    int treiber = 0;
    int anzahl = 0;

    cudaRuntimeGetVersion(&laufzeit);
    cudaDriverGetVersion(&treiber);
    printf("CUDA-Laufzeit im Programm: %d\n", laufzeit);
    printf("CUDA-Version des Treibers: %d\n", treiber);

    cudaError_t fehler = cudaGetDeviceCount(&anzahl);
    if (fehler != cudaSuccess) {
        printf("Fehler %d (%s): %s\n", (int)fehler, cudaGetErrorName(fehler), cudaGetErrorString(fehler));
        return 1;
    }
    printf("GPUs gefunden: %d\n", anzahl);
    return 0;
}
