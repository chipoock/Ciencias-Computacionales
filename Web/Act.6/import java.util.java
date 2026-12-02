import java.util.ArrayList;


public class Banco {
	//Atributos
	String nombreBanco;
	ArrayList<CuentaBancaria> cuentas;
	//Constructor
	public Banco(String nombreBanco) {
		this.nombreBanco = nombreBanco;
		cuentas = new ArrayList<CuentaBancaria>();
	}

	//Metodos
	public void agregarCuentas(CuentaBancaria cuenta){
		cuentas.add(cuenta);
	}	

	public void buscarCuenta(String numeroCuenta){
		
		for(int i = 0; i<cuentas.size(); i++){
			if(cuentas.get(i).getNumeroCuenta()== numeroCuenta){
				System.out.println(cuentas.get(i).getNumeroCuenta());
				System.out.println(cuentas.get(i).consultarSaldo());
			}
		}
	}

	public void mostrarCuentas(){
		
		for(int i = 0; i<cuentas.size(); i++){
			System.out.println(cuentas.get(i).getNumeroCuenta());
			System.out.println(cuentas.get(i).consultarSaldo());
		}
	}

	public void transferirFondos(String cuentaOrigen,String cuentaDestino, double monto){
		//aqui transferimos fondos	
	}
	
	public static void main(String[] args) {
		// TODO Auto-generated method stub
		Banco banCUT = new Banco("Banco CUTonala");
		Cliente aldo = new Cliente("Aldo Jimenez","0001");
		Cliente jose = new Cliente("Jose Rodriguez","0002");
		//System.out.println(jose.getNombre());
		//System.out.println(jose.getId());
		CuentaBancaria cbAldo = new CuentaBancaria("0152522",1147.50,aldo);
	        CuentaBancaria cbJose = new CuentaBancaria("0548589",8573.89,jose);
		//System.out.println(cbAldo.consultarSaldo());
		banCUT.agregarCuentas(cbAldo);
		banCUT.agregarCuentas(cbJose);
		//banCUT.mostrarCuentas();
		banCUT.buscarCuenta("015252sadasd2");
	
	}

}