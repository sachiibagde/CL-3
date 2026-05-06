import java.rmi.registry.LocateRegistry;
import java.rmi.registry.Registry;

public class HotelServer {

    public static void main(String[] args) {
        try {
            HotelImpl obj = new HotelImpl();

            // Connect to existing registry (DO NOT create new one)
            Registry registry = LocateRegistry.getRegistry();

            registry.rebind("HotelService", obj);

            System.out.println("Hotel Server is running...");
        } catch (Exception e) {
            System.out.println("Server Error: " + e);
        }
    }
}