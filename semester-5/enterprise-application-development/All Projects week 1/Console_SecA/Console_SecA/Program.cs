using System;
using my_math;
using SecA;
namespace danish
{
    class person
    {
        private int salary;
        private string name;

        public int Salary
        {
            get
            {
                return salary;
            }
            set
            {
                if (value < 0)
                {
                    salary = 0;
                }
                else
                {

                    salary = value;
                }
            }
        }

        public string Name
        {
            get
            {
                return name;
            }
            set
            {
                name = value;
            }
        }


    }
    class book
    {
        internal static void display(string temp)
        {

        }

    }
    class rent
    {
        public static void Main (string  [] args)
        {

            Console.Write(math.sum));
            //int num = 0;

            //num = Convert.ToInt32(Console.ReadLine());

            //Console.WriteLine(num);

            //int[] ary = [12, 14, 15, 13, 17];
            //foreach (int temp in ary)
            //{
            //    Console.WriteLine(temp);
            //}
            try
            {
                person obj = new person();
                obj.Salary = Convert.ToInt32(Console.ReadLine());

                Console.WriteLine(obj.Salary);
            }
            catch(Exception e)
            {
                Console.WriteLine (e.Message);

            }
        

            for (int i = 0; i < 10; i++)
            {
                Console.WriteLine("*");
            }

          
                
         
        }
    }

}