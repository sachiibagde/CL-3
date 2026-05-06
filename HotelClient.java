import java.rmi.registry.LocateRegistry;
import java.rmi.registry.Registry;
import java.util.Scanner;

public class HotelClient {

    public static void main(String[] args) {
        try {
            Registry registry = LocateRegistry.getRegistry("localhost", 1099);
            HotelInterface stub = (HotelInterface) registry.lookup("HotelService");

            Scanner sc = new Scanner(System.in);

            while (true) {
                System.out.println("\n1. Book Room");
                System.out.println("2. Cancel Booking");
                System.out.println("3. Exit");
                System.out.print("Enter choice: ");

                int choice = sc.nextInt();
                sc.nextLine(); // consume newline

                if (choice == 1) {
                    System.out.print("Enter Guest Name: ");
                    String name = sc.nextLine();
                    System.out.println(stub.bookRoom(name));

                } else if (choice == 2) {
                    System.out.print("Enter Guest Name: ");
                    String name = sc.nextLine();
                    System.out.println(stub.cancelBooking(name));

                } else {
                    break;
                }
            }

        } catch (Exception e) {
            System.out.println("Client Error: " + e);
        }
    }
}
