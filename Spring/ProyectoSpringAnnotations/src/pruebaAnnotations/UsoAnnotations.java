package pruebaAnnotations;

import org.springframework.context.support.ClassPathXmlApplicationContext;

public class UsoAnnotations {

	public static void main(String[] args) {
		// TODO Auto-generated method stub
		
		
		
		//CARGAR EL XML DE CONFIGURACION
		
        ClassPathXmlApplicationContext contexto = new ClassPathXmlApplicationContext("applicationContext.xml");

		
		//PEDIR UN BEAN AL CONTENEDOR
        
        Empleados Isaac = contexto.getBean("comercialExperimentado", Empleados.class);
		
		//USAR EL BEAN
        
        
        System.out.println(Isaac.getInforme());
        
        System.out.print(Isaac.getTareas());
        
		
		//CERRAR EL CONEXTO
        
        contexto.close();
        

	}

}
