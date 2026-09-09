package SpringMVC;

import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.ModelAttribute;
import org.springframework.web.bind.annotation.RequestMapping;

@Controller
@RequestMapping("/alumno")
public class ControladorAlumno {
	
	@RequestMapping("/muestraFormulario")
	public String muestraFormulario(Model modelo) {
		
		Alumno elAlumno = new Alumno();
		
		modelo.addAttribute("elAlumno", elAlumno);
		
		return "alumnoRegistroFrom";
	}
	
	
	@RequestMapping("/procesarFormulario")
	public String procesarForm(@ModelAttribute("elAlumno") Alumno elAlumno) {
				
		return "/confirmacionRegistro";
	}
	
	

}
