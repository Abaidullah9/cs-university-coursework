using danish;
using System;
using my_math;
using SecBMath_Lib;
namespace fraz
{
    class car
    {

    }
}
namespace ali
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
                if(value < 0)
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


    class bike
    {

        public static void Main (string[] args)
        {

            Console.WriteLine(secbmath.sum(12,14,14));
            

            //Console.WriteLine(num);

            //int[] ary = [12, 13, 15, 17, 20];

            //foreach (int temp in ary)
            //{ 

            //        Console.WriteLine(temp);
            //}

            try
            {
                System.Console.Write("Enter a salry: ");
                int num = 0;
                num = Convert.ToInt32(Console.ReadLine());
                person obj = new person();

                obj.Salary = num;

                Console.WriteLine(obj.Salary);
            }
            catch
            {
                Console.WriteLine("helo bhi again input");

            }
          

            for(int i = 0; i < 10; i++)
            {
                Console.WriteLine("*");
            }


                
          
        }

    }
}
namespace danish
{
    class classroom
    {
       
    }
}