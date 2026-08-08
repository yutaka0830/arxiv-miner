import matplotlib.pyplot as plt

categories = ['Manual Search\n(Web & Excel)', 'arxiv-miner\n(Proposed Tool)']
processing_times = [310.0, 1.42]

plt.figure(figsize=(6, 4))
bars = plt.bar(categories, processing_times, color=['#888888', '#2b5c8f'], width=0.4)

plt.ylabel('Processing Time (seconds)', fontsize=11)
plt.title('Execution Speed Comparison (50 Papers Mining)', fontsize=12, fontweight='bold')
plt.yscale('log')
plt.grid(axis='y', linestyle='--', alpha=0.7)

for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2.0, yval * 1.2, f"{yval:.2f}s", ha='center', va='bottom', fontsize=10, fontweight='bold')

plt.tight_layout()
plt.savefig('benchmark_result.pdf', format='pdf')
print("Successfully generated benchmark_result.pdf")
