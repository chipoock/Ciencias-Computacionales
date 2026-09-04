package pruebaAnnotations;

import javax.annotation.PostConstruct;
import javax.annotation.PreDestroy;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Qualifier;
import org.springframework.context.annotation.Scope;
import org.springframework.stereotype.Component;


@Component 
@Scope("singleton") // prototype
 public class ComercialExperimentado implements Empleados {
	
	
	@Autowired
	@Qualifier("informeFinancieroTrim4") //BeanId QUE debe utilizar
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
	
	
	
	//EJECUCION DEL CODIGO ANTES DE EJECUCUCION DEL BEAN	
	
	@PostConstruct	
	public void ejecutaAntesCreacion() {
		
		System.out.println("EJECUTADO ANTES DE LA CREACION DEL BEAN");
	}
	
	//EJECUCION DEL CODIGO DESPUES DE APAGADO DEL BEAN
	
	@PreDestroy
	public void ejecutaAntesDestruccion() {
		
		System.out.println("EJECUTADO ANTES DE LA DESTRUCCION DEL BEAN");
	}
	
	
	
	
	
}
