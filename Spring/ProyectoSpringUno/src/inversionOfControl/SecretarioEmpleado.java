package inversionOfControl;

public class SecretarioEmpleado implements Empleados {

	private CreacionInformes informeNuevo;
	
	private String gmail;
	
	private String nombreEmpresa;
	
	
	// GETTERS AND SETTERS
	
	public String getGmail() {
		return gmail;
	}

	public void setGmail(String gmail) {
		this.gmail = gmail;
	}

	public String getNombreEmpresa() {
		return nombreEmpresa;
	}

	public void setNombreEmpresa(String nombreEmpresa) {
		this.nombreEmpresa = nombreEmpresa;
	}

	
	
	
	
	
	
	//----------------------------------------------------------
	
	
	
	@Override
	public String toString() {
		return "SecretarioEmpleado [gmail=" + gmail + ", nombreEmpresa=" + nombreEmpresa + "]";
	}

	public void setInformeNuevo(CreacionInformes informeNuevo) {
		
		this.informeNuevo = informeNuevo;
	}

	@Override
	public String getTareas() {

		return "Gestionar la agenda de los jefes";
	}

	@Override
	public String getInforme() {
		// TODO Auto-generated method stub
		return "Informe Generado por el Secretario: " + informeNuevo.getInforme();
	}
	
	

}
