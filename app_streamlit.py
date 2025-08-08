import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# Title
st.title("Gene Expression Simulation using Herbal Treatment (cGAN Mockup)")

# Sidebar for user input
st.sidebar.header("Input Parameters")
herb = st.sidebar.selectbox("Select Herbal Compound", 
                            ["Curcumin", "Moringa", "Neem", "Tulsi", "Ashwagandha"])

# Simulate gene expression (random data for demonstration)
np.random.seed(hash(herb) % 123456)
genes = [f"Gene_{i}" for i in range(1, 21)]
expression = np.random.randn(20)

# Display results
st.subheader(f"Simulated Gene Expression for {herb}")
fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(genes, expression, color='skyblue')
plt.xticks(rotation=90)
plt.ylabel("Expression Level")
plt.tight_layout()
st.pyplot(fig)

# Download button for CSV
import pandas as pd
df = pd.DataFrame({'Gene': genes, 'Expression': expression})
csv = df.to_csv(index=False).encode('utf-8')
st.download_button("Download CSV", csv, f"{herb}_gene_expression.csv", "text/csv")

# Footer
st.markdown("---")
st.markdown("⚠️ This is a simulated output using mock data. Replace model logic with real cGAN predictions.")