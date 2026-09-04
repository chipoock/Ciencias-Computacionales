package pruebaAnnotations;

import org.springframework.beans.factory.annotation.Value;

public class DirectorFinanciero implements Empleados {
	
	
	private CreacionInforme informeFinanciero;
	


	@Override
	public String getTareas() {
		// TODO Auto-generated method stub
		return "Gestion y direccion de las operacciones financieros de la empresa";
	}

	@Override
	public String getInforme() {
		// TODO Auto-generated method stub
		return informeFinanciero.getInformeFinanciero();
	}


	public DirectorFinanciero(CreacionInforme informeFinanciero) {
		
		this.informeFinanciero = informeFinanciero;
	}

	
	
	// INDICAR QUE SE RESCATE LA PROPIEDAD DEL TXT
	
	@Value("${email}")
	private String email;

	
	@Value("${nombreEmpresa}")
	private String nombreEmpresa;

	public String getEmail() {
		return email;
	}

	public String getNombreEmpresa() {
		return nombreEmpresa;
	}
	

}
