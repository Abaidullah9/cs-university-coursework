using BO;

using Microsoft.Data.SqlClient;

namespace DA
{
    public class data
    {
        public static void save(person temp)
        {

            SqlConnection con = new SqlConnection("Data Source=(localdb)\\MSSQLLocalDB;Initial Catalog=SEC_A;Integrated Security=True;Connect Timeout=30;Encrypt=False;Trust Server Certificate=False;Application Intent=ReadWrite;Multi Subnet Failover=False");
            con.Open();


            string query = $"insert into tbl_emp (str_name,int_age,int_salary) values ('{temp.Name}',{temp.Age},{temp.Salary})";

            SqlCommand cmd = new SqlCommand (query, con);

            int num = cmd.ExecuteNonQuery();
            if (num > 0)
            {
                Console.WriteLine("Row inserted");
            }
            else
            {
                Console.WriteLine("Failed");
            }


            con.Close();







        }

    }
}
