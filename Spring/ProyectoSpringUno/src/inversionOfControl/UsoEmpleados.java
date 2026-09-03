package inversionOfControl;

import org.springframework.context.support.ClassPathXmlApplicationContext;

public class UsoEmpleados {

	public static void main(String[] args) {

		
		//Creacion de objetos tipo empleado
		
		/*
		
		Empleados empleado1 = new DirectorEmpleado();
		
		
		//Uso de los objetos Creados
		System.out.println(empleado1.getTareas());
		*/
		
		
		ClassPathXmlApplicationContext contexto = new ClassPathXmlApplicationContext("applicationContext.xml");
		contexto.setValidating(false); // Desactiva la validación XML que genera el choque
		contexto.setConfigLocation("ApplicationContext.xml"); // Asegúrate de coincidir mayúsculas/minúsculas del nombre
		contexto.refresh();		
		
		
		DirectorEmpleado juan = contexto.getBean("miEmpleado", DirectorEmpleado.class);
	    System.out.println(juan.getTareas());
		System.out.println(juan.getInforme());
		System.out.println(juan.getGmail());
		System.out.println(juan.getNombreEmpresa());

		
		
		
		/*SecretarioEmpleado maria = contexto.getBean("MiSecretarioEmpleado", SecretarioEmpleado.class);
		
		SecretarioEmpleado pablo = contexto.getBean("MiSecretarioEmpleado", SecretarioEmpleado.class);
		
		
		System.out.println("Gmail Pablo: " + pablo.getGmail());

		
		System.out.println(maria.getTareas());
		System.out.println(maria.getInforme());
		
		System.out.println("Gmail: " + maria.getGmail());
		System.out.println("Empresa: " + maria.getNombreEmpresa()); */


		
		contexto.close();
		
	}

}
