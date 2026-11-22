import java.util.Scanner;

public class aToB {
  public static void aToB(int a, int b) {
    int numberA = a;
    int numberB = b;

    for (int i = numberA; i <= numberB; i++) {
      System.out.println(i);
    }
  }

  public static void main(String[] args) {
    Scanner numberA = new Scanner(System.in);
    System.out.print("Enter number A: ");
    String numA = numberA.nextLine();
    int intNumberA = Integer.parseInt(numA);

    Scanner numberB = new Scanner(System.in);
    System.out.print("Enter number B: ");
    String numB = numberB.nextLine();
    int intNumberB = Integer.parseInt(numB);

    aToB(intNumberA, intNumberB);
  }
}
