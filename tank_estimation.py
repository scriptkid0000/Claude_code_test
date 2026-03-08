import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

# 시뮬레이션 파라미터
true_tank_count = 500  # 실제 탱크 생산량
sample_sizes = [10, 20, 50, 100]
num_simulations = 1000

# 추정 방법들

def mle_estimate(sample):
    return max(sample)

def bayesian_estimate(sample):
    """
    Bayesian estimate for the German Tank Problem.
    Uses a discrete posterior: P(N=k | data) ∝ 1/C(k, n) for k >= max(sample).
    Approximated via the posterior mean formula derived from the Pareto-like posterior.
    With a uniform improper prior on N, the posterior mean is:
        E[N | data] = (n + 1) / n * max(sample)  (for large samples)
    which is the standard Bayesian point estimate for this problem.
    """
    n = len(sample)
    m = max(sample)
    # Posterior mean with improper flat prior: (n+1)/n * m - (m - 1) correction is negligible
    return (n + 1) / n * m

def mean_estimate(sample):
    return np.mean(sample)

# 시뮬레이션 실행
results = {
    'MLE': [],
    'Bayesian': [],
    'Mean': []
}

for sample_size in sample_sizes:
    mle_estimates = []
    bayesian_estimates = []
    mean_estimates = []

    for _ in range(num_simulations):
        # 탱크 번호 무작위 샘플링
        sample = np.random.randint(1, true_tank_count + 1, sample_size)

        mle_estimates.append(mle_estimate(sample))
        bayesian_estimates.append(bayesian_estimate(sample))  # now deterministic
        mean_estimates.append(mean_estimate(sample))

    results['MLE'].append(mle_estimates)
    results['Bayesian'].append(bayesian_estimates)
    results['Mean'].append(mean_estimates)

# 결과 시각화
plt.figure(figsize=(15, 10))

for i, sample_size in enumerate(sample_sizes):
    plt.subplot(2, 2, i+1)
    sns.histplot(results['MLE'][i], label='MLE', kde=True, color='blue', alpha=0.5)
    sns.histplot(results['Bayesian'][i], label='Bayesian', kde=True, color='green', alpha=0.5)
    sns.histplot(results['Mean'][i], label='Mean', kde=True, color='red', alpha=0.5)

    plt.axvline(true_tank_count, color='black', linestyle='--', label='True Count')
    plt.title(f'Sample Size: {sample_size}')
    plt.xlabel('Estimated Tank Count')
    plt.ylabel('Frequency')
    plt.legend()

plt.tight_layout()
plt.savefig('tank_estimation_results.png', dpi=150)
plt.show()

# 평가 메트릭스
def evaluate_estimates(true_value, estimates):
    bias = np.mean(estimates) - true_value
    mse = np.mean((np.array(estimates) - true_value)**2)
    return bias, mse

print("평가 결과:")
for i, sample_size in enumerate(sample_sizes):
    print(f"\nSample Size: {sample_size}")
    for method in ['MLE', 'Bayesian', 'Mean']:
        bias, mse = evaluate_estimates(true_tank_count, results[method][i])
        print(f"  {method} - Bias: {bias:.2f}, MSE: {mse:.2f}")
