package inversionOfControl;

import org.springframework.context.support.ClassPathXmlApplicationContext;

public class UsoCicloBean {
	
	public static void main(String[] args) {
		
		
		//CARGAR EL XML DE CONFIGURACION
		ClassPathXmlApplicationContext contexto = new ClassPathXmlApplicationContext("applicationContext3.xml");
		
		
		//OBTENER EL BEAN
		
		Empleados Juan = contexto.getBean("miEmpleado", Empleados.class);
		
		System.out.println("\n" +Juan.getInforme());
		
		
		//CERRAR EL CONTEXTO
		contexto.close();
	}

}
