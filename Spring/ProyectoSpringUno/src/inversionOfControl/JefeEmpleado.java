package inversionOfControl;

public class JefeEmpleado implements Empleados {
	
	private CreacionInformes informeNuevo;

	public JefeEmpleado(CreacionInformes informeNuevo) {
		
		this.informeNuevo = informeNuevo;
	}

	public String getTareas() {
		
		return "Gestiono las cuestiones relativas a mis empleados de seccion";
	}

	@Override
	public String getInforme() {
		// TODO Auto-generated method stub
		return "Informe Creado por el Jefe: " + informeNuevo.getInforme();
	}

}
