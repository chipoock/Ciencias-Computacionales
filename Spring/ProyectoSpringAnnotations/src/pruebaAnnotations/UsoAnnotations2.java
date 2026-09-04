package pruebaAnnotations;

import org.springframework.context.annotation.AnnotationConfigApplicationContext;
import org.springframework.context.support.ClassPathXmlApplicationContext;

public class UsoAnnotations2 {

	public static void main(String[] args) {
		// TODO Auto-generated method stub


       //XML PARA ARCHIVO DE CONFIGURACION XML ClassPathXmlApplicationContext contexto = new ClassPathXmlApplicationContext("applicationContext.xml");

		
		//LEER EL CLASS DE CONFUGURACION
		AnnotationConfigApplicationContext contexto = new AnnotationConfigApplicationContext(EmpleadosConfig.class);
		
		
		
		//PEDIR BEAN AL CONTENEDOR XML
      /*  Empleados Isaac = contexto.getBean("comercialExperimentado", Empleados.class);
        
        Empleados Jesus = contexto.getBean("comercialExperimentado", Empleados.class);
        
        //APUNTAL AL MISMO OBJETO EN MEMORIA
        
        if(Isaac == Jesus) {
        	
        	System.out.println("Apuntan a la misma direccion de memoria");
        	
        	System.out.println(Isaac + "\n" + Jesus);

        } else {
        	
        	System.out.println("NO apuntan a la misma direccion de memoria");
        	
        	System.out.println(Isaac + "\n" + Jesus);
        	
        } */
		
		
		
		
		/*
		
		//PEDIR EN BEAN AL CONTENEDOR MEDIANTE JAVA
		
		Empleados juan = contexto.getBean("directorFinanciero", Empleados.class);
		
    	System.out.println(juan.getTareas());

    	System.out.println(juan.getInforme());  */
		
		//JAVA ANNOTATIONS
		DirectorFinanciero isaac = contexto.getBean("directorFinanciero", DirectorFinanciero.class);
    	System.out.println("Email del Director: " + isaac.getEmail());
    	System.out.println("Nombre de la Empresa: " + isaac.getNombreEmpresa());

        contexto.close();


	}

}
