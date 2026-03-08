import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import json

# 시뮬레이션 파라미터
true_tank_count = 500
sample_sizes = [10, 20, 50, 100]
num_simulations = 1000
np.random.seed(42)

def mle_estimate(sample):
    return max(sample)

def bayesian_estimate(sample):
    n = len(sample)
    m = max(sample)
    return (n + 1) / n * m

def mean_estimate(sample):
    return np.mean(sample)

results = {'MLE': [], 'Bayesian': [], 'Mean': []}

for sample_size in sample_sizes:
    mle_est, bay_est, mean_est = [], [], []
    for _ in range(num_simulations):
        sample = np.random.randint(1, true_tank_count + 1, sample_size)
        mle_est.append(mle_estimate(sample))
        bay_est.append(bayesian_estimate(sample))
        mean_est.append(mean_estimate(sample))
    results['MLE'].append(mle_est)
    results['Bayesian'].append(bay_est)
    results['Mean'].append(mean_est)

fig = make_subplots(rows=2, cols=2,
    subplot_titles=[f'Sample Size: {s}' for s in sample_sizes])

colors = {'MLE': 'blue', 'Bayesian': 'green', 'Mean': 'red'}

for i, sample_size in enumerate(sample_sizes):
    row, col = i // 2 + 1, i % 2 + 1
    show_legend = (i == 0)

    for method, color in colors.items():
        data = results[method][i]
        fig.add_trace(go.Histogram(
            x=data, name=method,
            marker_color=color, opacity=0.5,
            nbinsx=40,
            legendgroup=method,
            showlegend=show_legend,
        ), row=row, col=col)

    fig.add_vline(x=true_tank_count, line_dash='dash', line_color='black',
                  annotation_text='True=500' if i == 0 else '',
                  row=row, col=col)

fig.update_layout(
    title='German Tank Problem - Estimation Methods Comparison',
    height=700, barmode='overlay',
    legend=dict(orientation='h', y=1.05),
)
fig.update_xaxes(title_text='Estimated Tank Count')
fig.update_yaxes(title_text='Frequency')

fig.write_html('/home/user/Claude_code_test/tank_results.html')
print("저장 완료: /home/user/Claude_code_test/tank_results.html")
