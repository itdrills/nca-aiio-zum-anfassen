// reihe.cu – derselbe Handgriff für jeden Thread: zwei Vektoren addieren
__global__ void addiere(const float *a, const float *b, float *c, int n)
{
    int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i < n) {
        c[i] = a[i] + b[i];
    }
}
