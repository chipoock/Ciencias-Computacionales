package pruebaAnnotations;

import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.ComponentScan;
import org.springframework.context.annotation.Configuration;
import org.springframework.context.annotation.PropertySource;


@Configuration  //SE LE DICE A JAVA QUE ESTE ES NUESTRO ARCHIVO DE CONFIGURACION COMO EL XML

@ComponentScan("pruebaAnnotations") //SE LE DICE EL NOMBRE DE PAQUETE DONDE TIENE QUE SCANEAR EL ARCHIVO DE CONFUGURACION

@PropertySource("classpath:datosEmpresaPropiedades") //ARCHIVO EXTERNO DE CONFIGURACION USANDO UN TXT

public class EmpleadosConfig {
	
	
	//DEFINIR EL BEAN PARA INFORME InformeFinancieroDepCompras
	
	@Bean
	public CreacionInforme InformeFinancieroDepCompras() { //SERA EL ID DEL BEAN IYECTADO
		
		return new InformeFinancieroDepCompras();
	}
	
	
	//DEFINIR EL BEAN PARA DirectorFinanciero E INYECTAR DEPENDENCIAS
	@Bean
	public Empleados directorFinanciero() {
		
		
		return new DirectorFinanciero(InformeFinancieroDepCompras());
	}
}
