package inversionOfControl;

public class DirectorEmpleado implements Empleados {
	
	//Creacion de campo tipo creacion informe (interfaz)
	
	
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

	
	
	
	//METODO INIT EJECUTAR TAREAS ANTES DE QUE EL BEAN ESRE DISPONIOBLE.
	
	public void MetodoInit() {
		
		System.out.print("Dentro del metodo init. Aquií van las tareas a ejecutar antes de que el Bean este Listo");
		
		
	}
	
	
	
	//METODO DESTROY. EJECUTAR TAREAS DESPUES DE QUE EL BEAN HAYA SIDO UTILIZADO.
	
	public void MetodoDestroy() {
		
		System.out.print("Dentro del metodo Destroy. Aquií van las tareas a ejecutar Despues de utilizar el Bean");
		
		
	}
	
	
	
	
	
	//creacion de cosntructor que inyecta la dependencia
	public DirectorEmpleado(CreacionInformes informeNuevo) {
		
		this.informeNuevo = informeNuevo;
		
	}

	@Override
	public String getTareas() {
		// TODO Auto-generated method stub
		return "Gestionar la plantilla de la empresa";
	}

	@Override
	public String getInforme() {
		// TODO Auto-generated method stub
		return "informe creado por el director: " + informeNuevo.getInforme();
	}

}
