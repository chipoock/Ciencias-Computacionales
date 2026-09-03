package inversionOfControl;

import org.springframework.context.support.ClassPathXmlApplicationContext;

public class UsoSingletonPrototype {

    public static void main(String[] args) {
        
        // 1. Carga del XML de configuración
        ClassPathXmlApplicationContext contexto = new ClassPathXmlApplicationContext("applicationContext2.xml");
        
        // 2. Petición de beans al contenedor Spring
        SecretarioEmpleado maria = contexto.getBean("MiSecretarioEmpleado", SecretarioEmpleado.class);
        SecretarioEmpleado pedro = contexto.getBean("MiSecretarioEmpleado", SecretarioEmpleado.class);
        SecretarioEmpleado manolo = contexto.getBean("MiSecretarioEmpleado", SecretarioEmpleado.class);
        SecretarioEmpleado juan = contexto.getBean("MiSecretarioEmpleado", SecretarioEmpleado.class);
        SecretarioEmpleado ana = contexto.getBean("MiSecretarioEmpleado", SecretarioEmpleado.class);

        // 3. Imprimir el resultado
        System.out.println(maria);
        System.out.println(pedro);
        System.out.println(manolo);
        System.out.println(juan);
        System.out.println(ana);

        System.out.println(System.identityHashCode(maria));
        System.out.println(System.identityHashCode(pedro));
        System.out.println(System.identityHashCode(manolo));
        System.out.println(System.identityHashCode(juan));
        System.out.println(System.identityHashCode(ana));

        
        
        
       /* if(maria == pedro) {
        	
        	System.out.println("Apuntan al mismo Objeto");
        	
        } else {
        	
        	System.out.println("No apuntan al mismo Objeto");

        } */
        
        // 4. Cerrar el contexto para liberar recursos
        contexto.close();
    }
}