import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import json
import os
from pathlib import Path

# ==================== CONFIGURACIÓN DE LA PÁGINA ====================
st.set_page_config(
    page_title="Proxy Control Center",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================== ESTILOS CSS - UX MINIMALISTA ====================
st.markdown("""
<style>
    /* Paleta de colores clara y accesible */
    :root {
        --primary: #2E86AB;
        --success: #06A77D;
        --danger: #D62828;
        --warning: #F77F00;
        --neutral-light: #F0F3F6;
        --neutral-dark: #1A1A1A;
    }
    
    /* Fondo limpio */
    .main {
        background-color: #FFFFFF;
    }
    
    /* Tarjetas con sombra sutil */
    .card {
        background-color: var(--neutral-light);
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 16px;
        border-left: 4px solid var(--primary);
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
    }
    
    /* Estado de bloqueo visual */
    .blocked-badge {
        background-color: var(--danger);
        color: white;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
    }
    
    .allowed-badge {
        background-color: var(--success);
        color: white;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
    }
    
    /* Tipografía clara */
    h1, h2, h3 {
        color: var(--neutral-dark);
        font-weight: 700;
    }
    
    /* Botones accesibles */
    .stButton > button {
        border-radius: 8px;
        padding: 10px 20px;
        font-weight: 600;
        border: none;
        transition: all 0.3s ease;
    }
</style>
""", unsafe_allow_html=True)

# ==================== GESTIÓN DE DATOS ====================
DATA_FILE = "blocked_resources.json"

def load_data():
    """Cargar datos de recursos bloqueados"""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return {"ips": [], "ports": [], "history": []}

def save_data(data):
    """Guardar datos con confirmación"""
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

def add_to_history(action, target, resource_type):
    """Agregar evento al historial - Visibilidad del sistema"""
    data = load_data()
    data["history"].append({
        "timestamp": datetime.now().isoformat(),
        "action": action,
        "target": target,
        "type": resource_type
    })
    # Mantener solo últimos 100 eventos
    data["history"] = data["history"][-100:]
    save_data(data)
# ==================== VALIDACIÓN ====================
def validate_ip(ip):
    """Validar formato de IP"""
    parts = ip.split(".")
    if len(parts) != 4:
        return False
    try:
        return all(0 <= int(part) <= 255 for part in parts)
    except:
        return False

def validate_port(port):
    """Validar número de puerto"""
    try:
        num = int(port)
        return 1 <= num <= 65535
    except:
        return False

# ==================== INICIALIZAR SESIÓN ====================
if "show_success" not in st.session_state:
    st.session_state.show_success = False
if "success_message" not in st.session_state:
    st.session_state.success_message = ""

# ==================== HEADER CON VISIBILIDAD ====================
col1, col2, col3 = st.columns([2, 2, 1])
with col1:
    st.markdown("# 🛡️ Proxy Control Center")
with col3:
    data = load_data()
    total_blocked = len(data["ips"]) + len(data["ports"])
    st.metric("Recursos Bloqueados", total_blocked)

st.markdown("---")

# ==================== NAVEGACIÓN INTUITIVA ====================
tab1, tab2, tab3, tab4 = st.tabs([
    "📋 Dashboard",
    "🚫 Bloquear Recursos",
    "✅ Permitir Recursos",
    "📊 Historial & Análisis"
])

# ==================== TAB 1: DASHBOARD ====================
with tab1:
    st.subheader("Estado General del Sistema")
    
    data = load_data()
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric(
            "IPs Bloqueadas",
            len(data["ips"]),
            delta="IPs activas",
            delta_color="off"
        )
    
    with col2:
        st.metric(
            "Puertos Bloqueados",
            len(data["ports"]),
            delta="Puertos protegidos",
            delta_color="off"
        )
    
    with col3:
        active_today = len([
            h for h in data["history"]
            if datetime.fromisoformat(h["timestamp"]).date() == datetime.now().date()
        ])
        st.metric(
            "Acciones Hoy",
            active_today,
            delta="Cambios realizados",
            delta_color="off"
        )
    
    st.markdown("---")
    
    # Vista de IPs bloqueadas
    st.markdown("### 🔴 IPs Bloqueadas")
    if data["ips"]:
        ips_df = pd.DataFrame({
            "IP": data["ips"],
            "Bloqueada": ["✅ BLOQUEADA"] * len(data["ips"]),
            "Acción": ["Desbloquear"] * len(data["ips"])
        })
        
        for idx, row in enumerate(data["ips"]):
            col1, col2, col3 = st.columns([3, 2, 1])
            with col1:
                st.markdown(f"**{row}**")
            with col2:
                st.markdown('<span style="color: #D62828; font-weight: 600;">🔒 BLOQUEADA</span>', unsafe_allow_html=True)
            with col3:
                if st.button("🔓", key=f"unblock_ip_{idx}", help="Desbloquear esta IP"):
                    data["ips"].remove(row)
                    save_data(data)
                    add_to_history("DESBLOQUEADA", row, "IP")
                    st.session_state.show_success = True
                    st.session_state.success_message = f"✅ IP {row} desbloqueada exitosamente"
                    st.rerun()
    else:
        st.info("📌 No hay IPs bloqueadas. El sistema está completamente abierto.")
    
    st.markdown("---")
    
    # Vista de Puertos bloqueados
    st.markdown("### 🔴 Puertos Bloqueados")
    if data["ports"]:
        for idx, row in enumerate(data["ports"]):
            col1, col2, col3 = st.columns([3, 2, 1])
            with col1:
                st.markdown(f"**Puerto {row}**")
            with col2:
                st.markdown('<span style="color: #D62828; font-weight: 600;">🔒 BLOQUEADO</span>', unsafe_allow_html=True)
            with col3:
                if st.button("🔓", key=f"unblock_port_{idx}", help="Desbloquear este puerto"):
                    data["ports"].remove(row)
                    save_data(data)
                    add_to_history("DESBLOQUEADO", str(row), "PUERTO")
                    st.session_state.show_success = True
                    st.session_state.success_message = f"✅ Puerto {row} desbloqueado exitosamente"
                    st.rerun()
    else:
        st.info("📌 No hay puertos bloqueados. Todos los puertos están disponibles.")

# ==================== TAB 2: BLOQUEAR ====================
with tab2:
    st.subheader("Agregar Recursos al Bloqueo")
    st.markdown("*Ingresa IPs o puertos que deseas proteger*")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### 🚫 Bloquear IP")
        new_ip = st.text_input(
            "Dirección IP a bloquear",
            placeholder="Ej: 192.168.1.100",
            label_visibility="collapsed"
        )
        
        if st.button("🔒 Bloquear IP", key="btn_block_ip"):
            data = load_data()
            
            # VALIDACIÓN - Prevención de errores
            if not new_ip:
                st.error("⚠️ Por favor ingresa una IP")
            elif new_ip in data["ips"]:
                st.warning(f"⚠️ La IP {new_ip} ya está bloqueada")
            elif not validate_ip(new_ip):
                st.error("❌ Formato de IP inválido. Usa: XXX.XXX.XXX.XXX")
            else:
                # CONFIRMACIÓN - Control del usuario
                with st.container(border=True):
                    st.warning(f"🔒 Se bloqueará la IP: **{new_ip}**")
                    if st.button("✅ Confirmar bloqueo", key="confirm_block_ip"):
                        data["ips"].append(new_ip)
                        save_data(data)
                        add_to_history("BLOQUEADA", new_ip, "IP")
                        st.session_state.show_success = True
                        st.session_state.success_message = f"✅ IP {new_ip} bloqueada exitosamente"
                        st.rerun()
    
    with col2:
        st.markdown("#### 🚫 Bloquear Puerto")
        new_port = st.text_input(
            "Puerto a bloquear",
            placeholder="Ej: 8080",
            label_visibility="collapsed"
        )
        
        if st.button("🔒 Bloquear Puerto", key="btn_block_port"):
            data = load_data()
            
            # VALIDACIÓN
            if not new_port:
                st.error("⚠️ Por favor ingresa un puerto")
            elif not validate_port(new_port):
                st.error("❌ Puerto inválido. Debe ser entre 1 y 65535")
            elif int(new_port) in data["ports"]:
                st.warning(f"⚠️ El puerto {new_port} ya está bloqueado")
            else:
                # CONFIRMACIÓN
                with st.container(border=True):
                    st.warning(f"🔒 Se bloqueará el puerto: **{new_port}**")
                    if st.button("✅ Confirmar bloqueo", key="confirm_block_port"):
                        data["ports"].append(int(new_port))
                        save_data(data)
                        add_to_history("BLOQUEADO", new_port, "PUERTO")
                        st.session_state.show_success = True
                        st.session_state.success_message = f"✅ Puerto {new_port} bloqueado exitosamente"
                        st.rerun()
    
    # Mensaje de éxito
    if st.session_state.show_success:
        st.success(st.session_state.success_message)
        st.session_state.show_success = False

# ==================== TAB 3: PERMITIR ====================
with tab3:
    st.subheader("Desbloquear Recursos")
    st.markdown("*Selecciona recursos que deseas volver a permitir*")
    
    data = load_data()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### ✅ Desbloquear IPs")
        if data["ips"]:
            selected_ips = st.multiselect(
                "IPs a desbloquear",
                options=data["ips"],
                label_visibility="collapsed"
            )
            
            if selected_ips and st.button("🔓 Desbloquear IPs seleccionadas", key="btn_unblock_ips"):
                with st.container(border=True):
                    st.info(f"Se desbloqueará: {', '.join(selected_ips)}")
                    if st.button("✅ Confirmar desbloqueo", key="confirm_unblock_ips"):
                        for ip in selected_ips:
                            data["ips"].remove(ip)
                            add_to_history("DESBLOQUEADA", ip, "IP")
                        save_data(data)
                        st.session_state.show_success = True
                        st.session_state.success_message = f"✅ {len(selected_ips)} IP(s) desbloqueada(s)"
                        st.rerun()
        else:
            st.info("📌 No hay IPs bloqueadas")
    
    with col2:
        st.markdown("#### ✅ Desbloquear Puertos")
        if data["ports"]:
            selected_ports = st.multiselect(
                "Puertos a desbloquear",
                options=sorted(data["ports"]),
                label_visibility="collapsed"
            )
            
            if selected_ports and st.button("🔓 Desbloquear puertos seleccionados", key="btn_unblock_ports"):
                with st.container(border=True):
                    st.info(f"Se desbloqueará: {', '.join(map(str, selected_ports))}")
                    if st.button("✅ Confirmar desbloqueo", key="confirm_unblock_ports"):
                        for port in selected_ports:
                            data["ports"].remove(port)
                            add_to_history("DESBLOQUEADO", str(port), "PUERTO")
                        save_data(data)
                        st.session_state.show_success = True
                        st.session_state.success_message = f"✅ {len(selected_ports)} puerto(s) desbloqueado(s)"
                        st.rerun()
        else:
            st.info("📌 No hay puertos bloqueados")
    
    if st.session_state.show_success:
        st.success(st.session_state.success_message)
        st.session_state.show_success = False

# ==================== TAB 4: HISTORIAL ====================
with tab4:
    st.subheader("Historial de Cambios & Análisis")
    
    data = load_data()
    
    if data["history"]:
        # Filtros - Eficiencia
        col1, col2, col3 = st.columns(3)
        
        with col1:
            filter_action = st.selectbox(
                "Filtrar por acción",
                ["Todas", "BLOQUEADA", "DESBLOQUEADA", "BLOQUEADO", "DESBLOQUEADO"]
            )
        
        with col2:
            filter_type = st.selectbox(
                "Filtrar por tipo",
                ["Todos", "IP", "PUERTO"]
            )
        
        with col3:
            days_back = st.slider(
                "Últimos (días)",
                min_value=1,
                max_value=30,
                value=7
            )
        
        # Aplicar filtros
        cutoff_date = datetime.now() - timedelta(days=days_back)
        filtered_history = [
            h for h in data["history"]
            if datetime.fromisoformat(h["timestamp"]) >= cutoff_date
            and (filter_action == "Todas" or filter_action in h["action"])
            and (filter_type == "Todos" or filter_type == h["type"])
        ]
        
        # Mostrar historial
        st.markdown(f"**📊 {len(filtered_history)} eventos encontrados**")
        
        if filtered_history:
            for event in reversed(filtered_history):
                timestamp = datetime.fromisoformat(event["timestamp"])
                col1, col2, col3, col4 = st.columns([2, 2, 2, 1])
                
                with col1:
                    st.caption(timestamp.strftime("%Y-%m-%d %H:%M:%S"))
                
                with col2:
                    action_emoji = "🔒" if "BLOQUEADA" in event["action"] or "BLOQUEADO" in event["action"] else "🔓"
                    st.caption(f"{action_emoji} {event['action']}")
                
                with col3:
                    st.caption(f"**{event['target']}** ({event['type']})")
                
                with col4:
                    st.caption("✓")
        else:
            st.info("No hay eventos en este período")
    else:
        st.info("📌 El historial está vacío. Los cambios aparecerán aquí.")

