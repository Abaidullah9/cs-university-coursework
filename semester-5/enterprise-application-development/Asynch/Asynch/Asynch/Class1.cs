using System;
using System.Collections.Generic;
using System.Diagnostics.CodeAnalysis;
using System.Linq;
using System.Text;
using System.Threading.Tasks;
using System.Transactions;

namespace Asynch
{

    public class book()
    {
        public static async Task<int> sum(int num1, int num2)
        {
            Console.WriteLine("sum start");
            int s = num1 + num2;
            await Task.Delay(10000);
            Console.WriteLine("sum end");

            return s;
        }
        
    }



    internal class myclass
    {
        public static void danish()
        {

            Console.WriteLine("Main program");

            Task<int> temp = book.sum(20, 30);
            Console.WriteLine(temp);

            while (true)
            {
                Console.WriteLine("Enter numer");
                int temp2 = Convert.ToInt32(Console.ReadLine());

                for (int i = 0; i < temp2; i++)
                {
                    Console.Write("*");
                }
            }
        }
        public static void Main ()
        {

            danish();
            while (true)
            {
            }
        }

        


        
    }
}
