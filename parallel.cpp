#include <iostream>
#include <omp.h>
#include <thread>
#include <chrono>

double run() {
    auto start = std::chrono::high_resolution_clock::now();

#pragma omp parallel num_threads(3)
 {
        for (int i = omp_get_thread_num(); i < 6; i += 3) {
            std::this_thread::sleep_for(std::chrono::milliseconds(300));
        }
    }

    auto end = std::chrono::high_resolution_clock::now();
    std::chrono::duration<double> diff = end - start;
    return diff.count();
}

int main() {
    int runs = 5;
    double total = 0;

    for (int i = 0; i < runs; i++) {
        total += run();
    }

    std::cout << "OpenMP avg time: " << total / runs << " sec\n";
    return 0;
}