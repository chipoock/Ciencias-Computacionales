package pruebaAnnotations;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Component;

@Component 
 public class ComercialExperimentado implements Empleados {
	
	
	@Autowired
	 private CreacionInforme nuevoInforme;

	 
	/* @Autowired
	public ComercialExperimentado(CreacionInforme nuevoInforme) {

		this.nuevoInforme = nuevoInforme;
	} */

	 
	/* @Autowired
	 public void setNuevoInforme(CreacionInforme nuevoInforme) {
			this.nuevoInforme = nuevoInforme;
		} */
	 
	 
	 
	@Override
	public String getTareas() {
		// TODO Auto-generated method stub
		return "Vender, vender y vender mas!";
	}

	@Override
	public String getInforme() {
		// TODO Auto-generated method st ub
		//return "Ïnforme generado por el comercial";
		
		return nuevoInforme.getInformeFinanciero();
	}

	
}
