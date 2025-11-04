""" 
BB84 Quantum Key Distribution Protocol Demo
Using Qiskit Local Simulator - No Cloud Account Needed!

Perfect for workshops - visual, interactive, easy to understand

Run: streamlit run app.py
"""

import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
import time

# Page config
st.set_page_config(
    page_title="BB84 Protocol Demo",
    page_icon="🔐",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .big-metric {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        padding: 1rem;
    }
    .secure {
        background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);
        color: white;
        border-radius: 10px;
    }
    .compromised {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        color: white;
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

# Title
st.title("🔐 BB84 Quantum Key Distribution Protocol")
st.markdown("### Live Demo - Standard Chartered GBS Bangalore")

# Initialize simulator
simulator = AerSimulator()

# Sidebar controls
st.sidebar.header("⚙️ Protocol Configuration")

n_bits = st.sidebar.slider(
    "Number of Qubits",
    min_value=20,
    max_value=200,
    value=100,
    step=10,
    help="More qubits = longer key, but slower demo"
)

enable_eve = st.sidebar.checkbox(
    "🕵️ Enable Eavesdropper (Eve)",
    value=False,
    help="Simulates quantum eavesdropping attack"
)

show_details = st.sidebar.checkbox(
    "📊 Show Technical Details",
    value=False,
    help="Display quantum circuits and bit sequences"
)

st.sidebar.markdown("---")
st.sidebar.info("""
**BB84 Protocol Steps:**
1. Alice generates random bits & bases
2. Alice prepares quantum states
3. Quantum transmission
4. Bob measures in random bases
5. Basis reconciliation (public)
6. Key sifting
7. Error detection
8. Security verification
""")

# Main demo button
st.markdown("---")
col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])

with col_btn2:
    run_demo = st.button(
        "🚀 Run BB84 Protocol",
        type="primary",
        use_container_width=True
    )

st.markdown("---")

# Run BB84 Protocol
if run_demo:
    
    # Progress tracking
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    # Step 1: Alice generates random bits and bases
    status_text.text("Step 1/7: Alice generating random bits and bases...")
    progress_bar.progress(14)
    time.sleep(0.3)
    
    alice_bits = np.random.randint(0, 2, n_bits)
    alice_bases = np.random.randint(0, 2, n_bits) # 0 = Z basis, 1 = X basis
    
    # Step 2: Bob chooses random measurement bases
    status_text.text("Step 2/7: Bob choosing random measurement bases...")
    progress_bar.progress(28)
    time.sleep(0.3)
    
    bob_bases = np.random.randint(0, 2, n_bits)
    
    # Step 3: Quantum state preparation and transmission
    status_text.text("Step 3/7: Alice preparing quantum states...")
    progress_bar.progress(42)
    time.sleep(0.5)
    
    bob_measurements = []
    
    # Execute quantum circuits
    status_text.text("Step 4/7: Quantum transmission and Bob's measurement...")
    progress_bar.progress(56)
    
    for i in range(n_bits):
        # Create quantum circuit
        qc = QuantumCircuit(1, 1)
        
        # Alice's state preparation
        if alice_bits[i] == 1:
            qc.x(0) # Flip to |1⟩ if bit is 1
        
        if alice_bases[i] == 1: # X basis (Hadamard)
            qc.h(0)
        
        # Simulate eavesdropping
        if enable_eve:
            # Eve measures in random basis (disturbs the state!)
            eve_basis = np.random.randint(0, 2)
            if eve_basis == 1:
                qc.h(0)
            qc.measure(0, 0)
            
            # Re-prepare state (but it's now disturbed)
            job = simulator.run(qc, shots=1)
            result = job.result()
            eve_measurement = int(list(result.get_counts().keys())[0])
            
            # Eve re-prepares (but might be wrong)
            qc = QuantumCircuit(1, 1)
            if eve_measurement == 1:
                qc.x(0)
            if eve_basis == 1:
                qc.h(0)
        
        # Bob's measurement
        if bob_bases[i] == 1: # X basis measurement
            qc.h(0)
        qc.measure(0, 0)
        
        # Execute circuit
        job = simulator.run(qc, shots=1)
        result = job.result()
        measurement = int(list(result.get_counts().keys())[0])
        bob_measurements.append(measurement)
    
    # Step 5: Basis reconciliation
    status_text.text("Step 5/7: Public basis comparison and key sifting...")
    progress_bar.progress(70)
    time.sleep(0.3)
    
    # Find matching bases
    matching_indices = []
    for i in range(n_bits):
        if alice_bases[i] == bob_bases[i]:
            matching_indices.append(i)
    
    # Extract shared key
    alice_key = [alice_bits[i] for i in matching_indices]
    bob_key = [bob_measurements[i] for i in matching_indices]
    
    # Step 6: Error detection
    status_text.text("Step 6/7: Checking for eavesdropping (error analysis)...")
    progress_bar.progress(85)
    time.sleep(0.3)
    
    # Calculate error rate
    if len(alice_key) > 0:
        # Sample a subset for error checking
        test_size = max(1, len(alice_key) // 10)
        test_indices = np.random.choice(len(alice_key), test_size, replace=False)
        
        errors = sum(1 for i in test_indices if alice_key[i] != bob_key[i])
        qber = errors / test_size # Quantum Bit Error Rate
    else:
        qber = 1.0
    
    # Security threshold
    security_threshold = 0.11 # 11% for BB84
    is_secure = qber < security_threshold
    
    # Step 7: Complete
    status_text.text("Step 7/7: Protocol complete!")
    progress_bar.progress(100)
    time.sleep(0.5)
    
    progress_bar.empty()
    status_text.empty()
    
    # ========================================================================
    # DISPLAY RESULTS
    # ========================================================================
    
    st.success("✅ BB84 Protocol Execution Complete!")
    
    # Key metrics
    st.markdown("## 📊 Protocol Results")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Initial Qubits",
            n_bits,
            help="Number of qubits transmitted"
        )
    
    with col2:
        st.metric(
            "Matching Bases",
            len(matching_indices),
            delta=f"{len(matching_indices)/n_bits*100:.1f}%",
            help="Bases that matched between Alice and Bob"
        )
    
    with col3:
        st.metric(
            "Final Key Length",
            len(alice_key),
            help="Length of shared secret key"
        )
    
    with col4:
        qber_color = "normal" if is_secure else "inverse"
        st.metric(
            "QBER",
            f"{qber*100:.2f}%",
            delta="SECURE" if is_secure else "COMPROMISED",
            delta_color=qber_color,
            help="Quantum Bit Error Rate"
        )
    
    # Security status
    st.markdown("---")
    
    if is_secure:
        st.markdown(f"""
        <div class="secure">
            <div class="big-metric">🟢 CHANNEL SECURE</div>
            <p style="text-align: center; font-size: 1.2rem;">
                QBER = {qber*100:.2f}% < {security_threshold*100:.0f}% threshold
                <br>No eavesdropping detected. Safe to use key!
            </p>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="compromised">
            <div class="big-metric">🔴 SECURITY BREACH DETECTED</div>
            <p style="text-align: center; font-size: 1.2rem;">
                QBER = {qber*100:.2f}% > {security_threshold*100:.0f}% threshold
                <br>⚠️ Possible eavesdropping! ABORT key usage!
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    # Visualizations
    st.markdown("---")
    st.markdown("## 📈 Visual Analysis")
    
    tab1, tab2, tab3 = st.tabs(["📊 Protocol Flow", "🔍 Bit Comparison", "📉 Statistics"])
    
    with tab1:
        # Protocol flow diagram
        col_a, col_b = st.columns(2)
        
        with col_a:
            st.markdown("### Sifting Efficiency")
            
            fig_sifting = go.Figure(data=[
                go.Bar(
                    name='Process',
                    x=['Sent', 'Matching Bases', 'Final Key'],
                    y=[n_bits, len(matching_indices), len(alice_key)],
                    marker_color=['lightblue', 'lightgreen', 'gold']
                )
            ])
            fig_sifting.update_layout(
                yaxis_title="Number of Bits",
                showlegend=False,
                height=400
            )
            st.plotly_chart(fig_sifting, use_container_width=True)
        
        with col_b:
            st.markdown("### Basis Distribution")
            
            alice_z = sum(1 for b in alice_bases if b == 0)
            alice_x = n_bits - alice_z
            bob_z = sum(1 for b in bob_bases if b == 0)
            bob_x = n_bits - bob_z
            
            fig_bases = go.Figure(data=[
                go.Bar(name='Z Basis (|0⟩, |1⟩)', x=['Alice', 'Bob'], y=[alice_z, bob_z]),
                go.Bar(name='X Basis (|+⟩, |-⟩)', x=['Alice', 'Bob'], y=[alice_x, bob_x])
            ])
            fig_bases.update_layout(
                barmode='group',
                yaxis_title="Count",
                height=400
            )
            st.plotly_chart(fig_bases, use_container_width=True)
    
    with tab2:
        # Bit comparison
        st.markdown("### First 30 Bits Comparison")
        
        display_length = min(30, len(alice_key))
        
        comparison_df = pd.DataFrame({
            'Index': range(display_length),
            'Alice Bit': [alice_key[i] for i in range(display_length)],
            'Bob Bit': [bob_key[i] for i in range(display_length)],
            'Match': ['✓' if alice_key[i] == bob_key[i] else '✗' for i in range(display_length)]
        })
        
        # Color code mismatches
        def highlight_mismatch(row):
            if row['Match'] == '✗':
                return ['background-color: #ffcccc'] * len(row)
            return [''] * len(row)
        
        st.dataframe(
            comparison_df.style.apply(highlight_mismatch, axis=1),
            use_container_width=True,
            height=400
        )
        
        # Error summary
        total_errors = sum(1 for a, b in zip(alice_key, bob_key) if a != b)
        st.info(f"""
        **Error Summary:**
        - Total bits in key: {len(alice_key)}
        - Matching bits: {len(alice_key) - total_errors} ✓
        - Errors: {total_errors} ✗
        - Error rate: {qber*100:.2f}%
        """)
    
    with tab3:
        # Statistics
        col_stat1, col_stat2 = st.columns(2)
        
        with col_stat1:
            st.markdown("### Protocol Efficiency")
            
            efficiency_data = {
                'Metric': ['Basis Matching', 'Sifting Efficiency', 'Key Rate'],
                'Value': [
                    f"{len(matching_indices)/n_bits*100:.1f}%",
                    f"{len(alice_key)/n_bits*100:.1f}%",
                    f"{len(alice_key)/n_bits*100:.1f}%"
                ],
                'Expected': ['~50%', '~50%', '~50%']
            }
            
            st.table(pd.DataFrame(efficiency_data))
        
        with col_stat2:
            st.markdown("### Security Metrics")
            
            security_data = {
                'Metric': ['QBER', 'Security Threshold', 'Status', 'Eavesdropper'],
                'Value': [
                    f"{qber*100:.2f}%",
                    f"{security_threshold*100:.0f}%",
                    "🟢 SECURE" if is_secure else "🔴 COMPROMISED",
                    "Present" if enable_eve else "Not detected"
                ]
            }
            
            st.table(pd.DataFrame(security_data))
    
    # Technical details (if enabled)
    if show_details:
        st.markdown("---")
        st.markdown("## 🔬 Technical Details")
        
        with st.expander("📋 Complete Bit Sequences (First 50)"):
            detail_length = min(50, n_bits)
            
            detail_df = pd.DataFrame({
                'Index': range(detail_length),
                'Alice Bit': alice_bits[:detail_length],
                'Alice Basis': ['Z' if b == 0 else 'X' for b in alice_bases[:detail_length]],
                'Bob Basis': ['Z' if b == 0 else 'X' for b in bob_bases[:detail_length]],
                'Bob Measured': bob_measurements[:detail_length],
                'Bases Match': ['✓' if alice_bases[i] == bob_bases[i] else '✗' for i in range(detail_length)],
                'Used in Key': ['✓' if i in matching_indices else '✗' for i in range(detail_length)]
            })
            
            st.dataframe(detail_df, use_container_width=True)
        
        with st.expander("⚛️ Sample Quantum Circuits"):
            st.markdown("**Example 1: Encoding bit=0 in Z basis**")
            qc1 = QuantumCircuit(1, 1)
            qc1.measure(0, 0)
            st.code(qc1.draw(output='text'), language='text')
            st.caption("State: |0⟩ (no gates applied)")
            
            st.markdown("**Example 2: Encoding bit=1 in Z basis**")
            qc2 = QuantumCircuit(1, 1)
            qc2.x(0)
            qc2.measure(0, 0)
            st.code(qc2.draw(output='text'), language='text')
            st.caption("State: |1⟩ (X gate applied)")
            
            st.markdown("**Example 3: Encoding bit=0 in X basis**")
            qc3 = QuantumCircuit(1, 1)
            qc3.h(0)
            qc3.measure(0, 0)
            st.code(qc3.draw(output='text'), language='text')
            st.caption("State: |+⟩ = (|0⟩ + |1⟩)/√2")
            
            st.markdown("**Example 4: Encoding bit=1 in X basis**")
            qc4 = QuantumCircuit(1, 1)
            qc4.x(0)
            qc4.h(0)
            qc4.measure(0, 0)
            st.code(qc4.draw(output='text'), language='text')
            st.caption("State: |-⟩ = (|0⟩ - |1⟩)/√2")
        
        with st.expander("📊 Generated Shared Key (First 128 bits)"):
            if len(alice_key) >= 128:
                key_binary = ''.join(map(str, alice_key[:128]))
                key_hex = hex(int(key_binary, 2))[2:].upper().zfill(32)
                
                st.code(f"Binary: {key_binary}", language='text')
                st.code(f"Hex: {key_hex}", language='text')
                st.caption("This key can now be used for AES-256 encryption")
            else:
                st.warning(f"Key too short: {len(alice_key)} bits. Run with more qubits for 128+ bit key.")

else:
    # Initial instructions
    st.info("""
    ### 👆 Click "Run BB84 Protocol" to start the demonstration
    
    **What you'll see:**
    1. Real-time execution of the BB84 quantum key distribution protocol
    2. Alice and Bob generating a shared secret key
    3. Automatic eavesdropping detection
    4. Visual analysis of the protocol
    
    **Try it:**
    - First run: Leave eavesdropper **disabled** → See low QBER (~2-3%)
    - Second run: **Enable** eavesdropper → See high QBER (~25%+)
    
    This demonstrates quantum cryptography's unique advantage: **instant eavesdropping detection!**
    """)
    
    # Educational content
    st.markdown("---")
    st.markdown("## 📚 Understanding BB84")
    
    col_edu1, col_edu2 = st.columns(2)
    
    with col_edu1:
        st.markdown("""
        ### How It Works
        
        **1. Quantum States**
        - Z basis: |0⟩ and |1⟩ (standard)
        - X basis: |+⟩ and |-⟩ (superposition)
        
        **2. Key Generation**
        - Alice sends qubits in random states
        - Bob measures in random bases
        - ~50% bases match → shared key
        
        **3. Security**
        - Eve's measurement disturbs states
        - Increased error rate detected
        - Protocol aborted if unsafe
        """)
    
    with col_edu2:
        st.markdown("""
        ### Why It's Unbreakable
        
        **Physical Security:**
        - Based on quantum mechanics laws
        - Not mathematical complexity
        - Can't be broken by any computer
        
        **Instant Detection:**
        - Classical: Breach goes unnoticed
        - Quantum: Immediate alert
        - No silent eavesdropping possible
        
        **Real-World Use:**
        - Bank data center links
        - Government communications
        - Critical infrastructure
        """)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: gray;'>
    <p><strong>BB84 Quantum Key Distribution Protocol</strong></p>
    <p>Standard Chartered GBS Bangalore | Cybersecurity Team</p>
    <p>Using Qiskit Aer Simulator - No cloud account required</p>
</div>
""", unsafe_allow_html=True)
